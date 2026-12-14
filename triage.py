"""Triage logic: validation, batched Groq calls, output cleaning, pandas ordering.
No Streamlit imports, so it can be tested on its own."""
import hashlib
import json
import re
import time
from pathlib import Path

import groq
import pandas as pd

MODEL = "openai/gpt-oss-20b"          # cheap + fast; change here only
BATCH_SIZE, MAX_SUBJECT, MAX_DESC, CONF_MIN = 5, 100, 500, 0.75
REQUIRED = ["ticket_id", "customer_tier", "channel", "subject", "description", "created_at"]
CATEGORIES = {"Billing", "Technical", "Account", "Feature Request", "Other"}
PRIORITIES = {"P1", "P2", "P3", "P4"}
TIER_RANK = {"Enterprise": 0, "Pro": 1, "Free": 2}
SYSTEM_PROMPT = (Path(__file__).parent / "prompts" / "triage_system.txt").read_text(encoding="utf-8")

# A reply that mentions money-back, guarantees, durations or dates is rejected.
UNSAFE = re.compile(
    r"refund|credit(ed)? back|guarantee|within \d|\b\d+\s*(hours?|days?|weeks?)\b"
    r"|by (mon|tues|wednes|thurs|fri|satur|sun)day|tomorrow|tonight|\beod\b", re.I)

FALLBACK = dict(category="Other", priority="P3", sentiment="Neutral", confidence=0.0,
                needs_human_review=True, reasoning="AI unavailable - triage manually",
                next_steps="", draft_reply=None)


# GPT-OSS 20B supports Groq Strict Structured Outputs.
# Every field is required; draft_reply is explicitly nullable.
TRIAGE_RESPONSE_FORMAT = {
    "type": "json_schema",
    "json_schema": {
        "name": "support_ticket_triage",
        "strict": True,
        "schema": {
            "type": "object",
            "properties": {
                "results": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "id": {"type": "integer"},
                            "category": {"type": "string", "enum": ["Billing", "Technical", "Account", "Feature Request", "Other"]},
                            "priority": {"type": "string", "enum": ["P1", "P2", "P3", "P4"]},
                            "sentiment": {"type": "string", "enum": ["Positive", "Neutral", "Negative", "Frustrated"]},
                            "confidence": {"type": "number"},
                            "needs_human_review": {"type": "boolean"},
                            "reasoning": {"type": "string"},
                            "next_steps": {"type": "array", "items": {"type": "string"}},
                            "draft_reply": {"type": ["string", "null"]}
                        },
                        "required": ["id", "category", "priority", "sentiment", "confidence", "needs_human_review", "reasoning", "next_steps", "draft_reply"],
                        "additionalProperties": False
                    }
                }
            },
            "required": ["results"],
            "additionalProperties": False
        }
    }
}


class AuthError(RuntimeError):
    pass


# ---------- data handling ----------
def validate(df: pd.DataFrame) -> pd.DataFrame:
    if df is None or df.empty:
        raise ValueError("The file is empty.")
    df.columns = df.columns.astype(str).str.strip().str.lower()
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"Wrong file: missing column(s) {', '.join(missing)}.")
    df = df[REQUIRED].dropna(subset=["ticket_id", "subject", "description"]).astype(str)
    df = df.apply(lambda s: s.str.strip())
    df["customer_tier"] = df["customer_tier"].str.title()
    df["channel"] = df["channel"].str.title()
    df["created_at"] = pd.to_datetime(df["created_at"], errors="coerce")
    if df.empty:
        raise ValueError("No usable rows: ticket_id, subject and description must be filled.")
    if df["ticket_id"].duplicated().any():
        raise ValueError("ticket_id values must be unique.")
    return df.reset_index(drop=True)


def counts(df: pd.DataFrame) -> pd.DataFrame:
    return pd.crosstab(df["channel"], df["customer_tier"], margins=True, margins_name="Total")


# ---------- LLM step ----------
def _clean(s: str, limit: int) -> str:
    return re.sub(r"[<>]", "", re.sub(r"\s+", " ", s)).strip()[:limit]


def _key(r) -> str:
    raw = f"{r.customer_tier}|{r.channel}|{_clean(r.subject, MAX_SUBJECT)}|{_clean(r.description, MAX_DESC)}"
    return hashlib.sha1(raw.encode()).hexdigest()


def _call_batch(client, rows):
    """One request for several tickets: the system prompt is paid once, not per ticket."""
    payload = "\n".join(
        f'<t id="{i}" tier="{r.customer_tier}" ch="{r.channel}">'
        f'{_clean(r.subject, MAX_SUBJECT)} | {_clean(r.description, MAX_DESC)}</t>'
        for i, r in enumerate(rows))
    last = None
    for attempt in range(3):
        try:
            resp = client.chat.completions.create(
                model=MODEL, temperature=0, max_tokens=200 * len(rows) + 50,
                response_format=TRIAGE_RESPONSE_FORMAT,
                messages=[{"role": "system", "content": SYSTEM_PROMPT},
                          {"role": "user", "content": payload}])
            content = resp.choices[0].message.content
            if not content:
                raise ValueError("Groq returned an empty response.")
            data = json.loads(content)
            if not isinstance(data, dict) or not isinstance(data.get("results"), list):
                raise ValueError("Groq response must contain a results array.")
            out = {}
            for item in data["results"]:
                if isinstance(item, dict) and "id" in item:
                    out[int(item["id"])] = item
            return out, resp.usage.total_tokens
        except groq.AuthenticationError:
            raise AuthError("Invalid GROQ_API_KEY. Check your secrets / .env file.")
        except (groq.APIError, json.JSONDecodeError, KeyError, TypeError, ValueError) as e:
            last = e
            time.sleep(2 ** attempt)
    raise RuntimeError(f"Groq request failed after 3 tries: {last}")


def _normalize(raw: dict) -> dict:
    """Never trust model output: validate enums, enforce reply rules in code."""
    cat, pri = raw.get("category"), raw.get("priority")
    valid = cat in CATEGORIES and pri in PRIORITIES
    try:
        conf = min(max(float(raw.get("confidence", 0)), 0.0), 1.0)
    except (TypeError, ValueError):
        conf = 0.0
    review = bool(raw.get("needs_human_review")) or conf < CONF_MIN or not valid
    reply = raw.get("draft_reply")
    reply = reply.strip() if isinstance(reply, str) and reply.strip().lower() not in ("", "null") else None
    if reply and UNSAFE.search(reply):
        reply, review = None, True
    if reply and len(reply.split()) > 100:
        reply = " ".join(reply.split()[:100])
    if review:
        reply = None
    steps = raw.get("next_steps")
    steps = "; ".join(map(str, steps[:2])) if isinstance(steps, list) else str(steps or "")
    return dict(category=cat if valid else "Other", priority=pri if valid else "P3",
                sentiment=str(raw.get("sentiment", "Neutral")), confidence=round(conf, 2),
                needs_human_review=review, reasoning=str(raw.get("reasoning", ""))[:200],
                next_steps=steps, draft_reply=reply)


def route(category: str, priority: str) -> str:
    """Queue is derived in code, so the model never spends tokens on it."""
    if category == "Technical":
        return "Tier 2 Engineering" if priority in ("P1", "P2") else "General Support"
    return {"Billing": "Billing & Finance", "Account": "Identity & Access Support",
            "Feature Request": "Product Feedback"}.get(category, "Triage Review Queue")


# ---------- pandas ordering (critical rule) ----------
def order(df: pd.DataFrame) -> pd.DataFrame:
    """Enterprise + P1 always first. Nothing here (or anywhere) closes a ticket."""
    df = df.copy()
    ent_p1 = df["customer_tier"].eq("Enterprise") & df["priority"].eq("P1")
    df["status"] = "Open"
    df.loc[ent_p1, "status"] = "Open - escalated (never auto-close)"
    df["_rest"] = ~ent_p1                                  # False sorts first
    df["_tier"] = df["customer_tier"].map(TIER_RANK).fillna(9)
    return (df.sort_values(["_rest", "priority", "_tier", "created_at"], kind="stable")
              .drop(columns=["_rest", "_tier"]).reset_index(drop=True))


# ---------- pipeline ----------
def run_triage(df, client, cache, progress=None):
    """Returns (ordered_df, tokens_used, error_messages). `cache` skips repeat tickets."""
    df = df.assign(ckey=[_key(r) for r in df.itertuples()])
    todo = list(df[~df["ckey"].isin(cache)].drop_duplicates("ckey").itertuples())
    tokens, errors = 0, []
    for s in range(0, len(todo), BATCH_SIZE):
        chunk = todo[s:s + BATCH_SIZE]
        try:
            out, used = _call_batch(client, chunk)
            tokens += used
            for i, r in enumerate(chunk):
                if i in out:
                    cache[r.ckey] = _normalize(out[i])
                else:
                    errors.append(f"No AI result for ticket {r.ticket_id}.")
        except AuthError:
            raise
        except RuntimeError as e:
            errors.append(str(e))
        if progress:
            progress(min(s + BATCH_SIZE, len(todo)) / len(todo))
    res = pd.DataFrame([cache.get(k, FALLBACK) for k in df["ckey"]])
    out = pd.concat([df.drop(columns="ckey").reset_index(drop=True), res], axis=1)
    out["queue"] = [route(c, p) for c, p in zip(out["category"], out["priority"])]
    return order(out), tokens, errors
