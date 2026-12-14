import os
from pathlib import Path

import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

import triage as T

load_dotenv()
SAMPLE = Path(__file__).parent / "data" / "support_tickets.csv"
SHOW = ["ticket_id", "customer_tier", "channel", "subject", "category", "priority", "queue",
        "needs_human_review", "reasoning", "draft_reply", "status"]

st.set_page_config(page_title="Support Ticket Triage", page_icon="🎫", layout="wide")
ss = st.session_state
ss.setdefault("cache", {})
ss.setdefault("tokens", 0)


def api_key():
    try:
        return st.secrets.get("GROQ_API_KEY") or os.getenv("GROQ_API_KEY")
    except Exception:  # no secrets file locally
        return os.getenv("GROQ_API_KEY")


st.title("🎫 Support Ticket Triage Assistant")
key = api_key()
if not key:
    st.warning("GROQ_API_KEY not found. Add it to .env (local) or app Secrets (cloud).")

# ---- upload + validate ----
up = st.file_uploader("Upload support_tickets.csv", type="csv")
use_sample = st.checkbox("Use the sample CSV (data/support_tickets.csv)")
try:
    if up:
        raw, src = pd.read_csv(up), up.name
    elif use_sample:
        raw, src = pd.read_csv(SAMPLE), "sample"
    else:
        st.info("Upload a CSV to begin.")
        st.stop()
    df = T.validate(raw)
except pd.errors.EmptyDataError:
    st.error("The file is empty.")
    st.stop()
except (ValueError, UnicodeDecodeError) as e:
    st.error(str(e))
    st.stop()

st.subheader("Preview")
st.dataframe(df.head(20), use_container_width=True, hide_index=True)
st.subheader("Open tickets by channel and customer tier")
st.dataframe(T.counts(df), use_container_width=True)  # pandas, not LLM

# ---- run triage ----
n = st.number_input("Tickets to triage (fewer = fewer tokens)", 1, len(df), len(df))
if st.button("Run AI triage", type="primary", disabled=not key):
    bar = st.progress(0.0, "Triaging...")
    try:
        res, used, errs = T.run_triage(df.head(int(n)), Groq(api_key=key), ss.cache, bar.progress)
        ss.update(result=res, errs=errs, sig=(src, len(df)))
        ss.tokens += used
    except T.AuthError as e:
        st.error(str(e))
    bar.empty()

# ---- results ----
if ss.get("sig") == (src, len(df)) and "result" in ss:
    res = ss.result
    for e in ss.errs:
        st.warning(e)
    if ss.errs:
        st.caption("Failed tickets are marked 'AI unavailable' and need manual triage. Run again to retry only those.")
    ent = res["status"].str.contains("escalated").sum()
    a, b, c, d = st.columns(4)
    a.metric("Triaged", len(res))
    b.metric("Enterprise P1", int(ent))
    c.metric("Need human review", int(res["needs_human_review"].sum()))
    d.metric("Tokens used (session)", f"{ss.tokens:,}")

    pick = st.multiselect("Filter by priority", sorted(T.PRIORITIES), default=sorted(T.PRIORITIES))
    view = res[res["priority"].isin(pick)]
    if view.empty:
        st.info("No tickets match this filter.")
    else:
        st.dataframe(view[SHOW], use_container_width=True, hide_index=True)
    st.download_button("Download triaged tickets (CSV)", res.to_csv(index=False).encode("utf-8"),
                       "triaged_tickets.csv", "text/csv")
