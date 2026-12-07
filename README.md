# Revolut Customer Operations & Escalation Governance

Decision-support prototype built for the MSc in FinTech module *Leadership, Organisational Culture and Human Factors in FinTech (H9LOCHFFT)*.

## Dataset & Reproduction
- **Source:** Consumer Financial Protection Bureau (CFPB) Consumer Complaint Database (`complaints.csv`)
- **Direct Download URL:** `https://files.consumerfinance.gov/ccdb/complaints.csv.zip`
- **Licence:** Public Domain (`CC0 1.0`)
- **Reproduction:** Place `complaints.csv` in this directory and run `py analyze_complaints.py` followed by `py extract_details.py` to regenerate `summary.json` and `details.json`.

## Live Pages
- `index.html`: Stakeholder landing page introducing the Human Escalation & Hold-Review Desk proposal.
- `app.html`: Interactive operational decision view reading from `summary.json`, featuring the hidden metric, staffing simulator, and stakeholder escalation trace route.
