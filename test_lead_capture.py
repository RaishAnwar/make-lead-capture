import unittest
from lead_capture_simulation import process_lead

class TestLeadCapture(unittest.TestCase):
    def setUp(self):
        self.leads = []
        self.valid = {"name": "Sam Carter", "email": "sam@example.com",
                      "phone": "+1 555 010 2233", "message": "Need a quote"}
    def test_valid_lead_saved_with_all_actions(self):
        status, actions = process_lead(self.valid, self.leads)
        self.assertEqual(status, "saved")
        self.assertEqual(actions, ["sheet_row_added", "owner_alert_sent", "lead_followup_sent"])
        self.assertEqual(len(self.leads), 1)
    def test_duplicate_lead_skipped(self):
        process_lead(self.valid, self.leads)
        status, actions = process_lead(dict(self.valid), self.leads)
        self.assertEqual(status, "duplicate_skipped")
        self.assertEqual(actions, [])
        self.assertEqual(len(self.leads), 1)
    def test_missing_contact_rejected(self):
        status, _ = process_lead({"name": "X", "email": "", "phone": ""}, self.leads)
        self.assertEqual(status, "rejected_invalid")
        self.assertEqual(len(self.leads), 0)
    def test_phone_only_lead_saved_without_email_followup(self):
        status, actions = process_lead(
            {"name": "Riya Shah", "email": "", "phone": "+91 98200 12345", "message": "Call me"},
            self.leads)
        self.assertEqual(status, "saved")
        self.assertNotIn("lead_followup_sent", actions)
    def test_missing_name_rejected(self):
        status, _ = process_lead({"name": "", "email": "a@b.com", "phone": ""}, self.leads)
        self.assertEqual(status, "rejected_invalid")

if __name__ == "__main__":
    unittest.main(verbosity=2)
