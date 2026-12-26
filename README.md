# Make.com Lead Capture Automation

A new lead fills your form and nobody sees it until tomorrow. This scenario saves every lead to Google Sheets, alerts you instantly, and sends the lead a follow-up, with duplicates filtered out.

This is a self-built demo with fictional data. It is not client work.

## Proof in this repo

- `make-scenario-blueprint.json`: the full 7-step scenario, webhook to validation filter to dedupe check to sheet row to owner alert to lead follow-up
- `lead_capture_simulation.py`: the same logic as runnable Python, so the behaviour is tested, not just drawn
- `test_lead_capture.py`: 5 tests covering a valid lead, a duplicate lead, missing contact details, a phone-only lead, and a missing name

```bash
python3 lead_capture_simulation.py
python3 -m unittest test_lead_capture -v
# Ran 5 tests - OK
```

## Setup

1. Create the scenario in your Make account from the blueprint structure
2. Connect your own Google Sheets and email accounts inside Make
3. Point your form or website webhook at the Make webhook URL
4. Replace the demo owner email with yours and send one test lead

## Costs and honest limits

The scenario runs on your own Make plan. Each lead uses a small number of operations, so check your plan volume before launch. This captures and routes leads. It does not confirm calendar appointments or send WhatsApp messages unless those modules are added and tested separately. You connect your own accounts, I never need your passwords.

Free sample: message me your current lead process and I will map the scenario steps before you order.
