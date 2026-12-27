from email.message import EmailMessage
from pathlib import Path
import unittest

from mailpilot.parser import MAX_EMAIL_BYTES, parse_email

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "emails"


class ParserTests(unittest.TestCase):
    def test_plain_fixture(self):
        parsed = parse_email((FIXTURES / "interview.eml").read_bytes())
        self.assertEqual(parsed.subject, "Interview invitation")
        self.assertEqual(parsed.message_id, "<interview-001@example.invalid>")
        self.assertEqual(parsed.sent_at, "2026-12-27T10:00:00+05:30")
        self.assertIn("January 5", parsed.plain_text)
        self.assertEqual(parsed.attachments, ())

    def test_thread_references(self):
        parsed = parse_email((FIXTURES / "interview-rescheduled.eml").read_bytes())
        self.assertEqual(parsed.in_reply_to, "<interview-001@example.invalid>")
        self.assertEqual(parsed.references, "<interview-001@example.invalid>")

    def test_multipart_and_encoded_header(self):
        email = EmailMessage()
        email["Subject"] = "Réservation — Café"
        email.set_content("Safe plain text.")
        email.add_alternative("<script>alert('ignore')</script>", subtype="html")
        email.add_attachment(b"fake PDF", maintype="application", subtype="pdf", filename="sample.pdf")
        parsed = parse_email(email.as_bytes())
        self.assertEqual(parsed.subject, "Réservation — Café")
        self.assertEqual(parsed.plain_text, "Safe plain text.")
        self.assertEqual(parsed.attachments[0].filename, "sample.pdf")
        self.assertEqual(parsed.attachments[0].content_type, "application/pdf")

    def test_html_only_is_not_rendered(self):
        parsed = parse_email(b"Content-Type: text/html\n\n<script>never execute</script>")
        self.assertIsNone(parsed.plain_text)

    def test_invalid_or_missing_date(self):
        self.assertIsNone(parse_email(b"Date: invalid\n\nbody").sent_at)
        self.assertIsNone(parse_email(b"Subject: Missing date\n\nbody").sent_at)

    def test_unknown_timezone_is_not_invented(self):
        parsed = parse_email(b"Date: Sun, 27 Dec 2026 10:00:00 -0000\n\nbody")
        self.assertEqual(parsed.sent_at, "2026-12-27T10:00:00")

    def test_fingerprint_is_stable(self):
        raw = b"Subject: A\n\nbody"
        self.assertEqual(parse_email(raw).fingerprint, parse_email(raw).fingerprint)
        self.assertNotEqual(parse_email(raw).fingerprint, parse_email(raw + b"!").fingerprint)

    def test_size_limit(self):
        with self.assertRaises(ValueError):
            parse_email(b"a" * (MAX_EMAIL_BYTES + 1))


if __name__ == "__main__":
    unittest.main()
