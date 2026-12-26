"""Simulation of the Make.com lead capture scenario logic.
Same steps as make-scenario-blueprint.json, runnable and tested locally.
Fictional demo data, not client work.
"""
import re
from datetime import datetime, timezone

def process_lead(payload, existing, now=None):
    """Return (status, actions). existing = list of saved lead dicts."""
    now = now or datetime.now(timezone.utc)
    name = (payload.get("name") or "").strip()
    email = (payload.get("email") or "").strip().lower()
    phone = re.sub(r"[^0-9+]", "", payload.get("phone") or "")
    message = (payload.get("message") or "").strip()
    if not name or not (("@" in email) or len(phone) >= 7):
        return "rejected_invalid", []
    for lead in existing:
        if (email and lead.get("email") == email) or (phone and lead.get("phone") == phone):
            return "duplicate_skipped", []
    saved = {"timestamp": now.isoformat(), "name": name, "email": email,
             "phone": phone, "message": message, "status": "New"}
    existing.append(saved)
    actions = ["sheet_row_added", "owner_alert_sent"]
    if "@" in email:
        actions.append("lead_followup_sent")
    return "saved", actions

if __name__ == "__main__":
    leads = []
    demo = [
        {"name": "Sam Carter", "email": "sam@example.com", "phone": "+1 555 010 2233", "message": "Need a quote"},
        {"name": "Sam Carter", "email": "sam@example.com", "phone": "+1 555 010 2233", "message": "Need a quote"},
        {"name": "No Contact", "email": "", "phone": "", "message": "hi"},
        {"name": "Riya Shah", "email": "", "phone": "+91 98200 12345", "message": "Call me back"},
    ]
    for p in demo:
        print(p["name"], "->", process_lead(p, leads))
    print("saved leads:", len(leads))
