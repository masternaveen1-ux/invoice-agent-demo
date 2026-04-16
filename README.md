# Invoice Processing Agent — Demo

WAT framework prototype: autonomous invoice processing from receipt to scheduled payment.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy to Streamlit Cloud (free, 5 minutes)

1. Push this folder to a GitHub repo
2. Go to https://share.streamlit.io
3. Click **New app** → connect your repo → set `app.py` as the main file
4. Add your secret in **Settings → Secrets**:
   ```
   GEMINI_API_KEY = "your-key-here"
   ```
5. Click **Deploy** — live URL in ~60 seconds

## What the demo shows

- **Process Invoice** — upload or paste an invoice, watch the agent run step by step
- **Approve / Reject** — simulate human approval workflows
- **Audit Log** — session history of all processed invoices

## Architecture

```
Workflow (CLAUDE.md)
    └── Agent (agent.py) — Gemini 2.0 Flash orchestration
            ├── extract_invoice_data.py
            ├── validate_invoice.py
            ├── match_purchase_order.py
            ├── route_approval.py
            ├── post_accounting_entry.py
            ├── schedule_payment.py
            └── log_audit_trail.py
```
