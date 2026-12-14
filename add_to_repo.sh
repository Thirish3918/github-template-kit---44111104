#!/usr/bin/env bash
# Run from the ROOT of your cloned repo, after copying the `project` folder into it.
set -e
[ -d project ] || { echo "Copy the 'project' folder here first."; exit 1; }
c() { git add "$1" 2>/dev/null; shift; git add "$@"; }

git add project/requirements.txt project/.env.example project/.gitignore project/.streamlit/secrets.toml.example
git commit -m "Add project setup: requirements, env example, gitignore"

git add project/scripts/make_sample_data.py project/data/support_tickets.csv
git commit -m "Add synthetic sample dataset (90 tickets) and generator script"

git add project/prompts/triage_system.txt
git commit -m "Add triage system prompt with guardrails and JSON schema"

git add project/triage.py
git commit -m "Add triage logic: validation, batched Groq calls, output cleaning, P1 ordering"

git add project/app.py
git commit -m "Add Streamlit UI: upload, counts, triage, filter, CSV download"

git add project/README.md project/test-log.md
git commit -m "Add README and test log template"

git push
echo "Done."
