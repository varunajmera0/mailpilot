"""Parse EML messages without rendering HTML or executing attachments."""

from dataclasses import dataclass
from datetime import datetime
from email import policy
from email.parser import BytesParser
from email.utils import parsedate_to_datetime
from hashlib import sha256

MAX_EMAIL_BYTES = 5 * 1024 * 1024


@dataclass(frozen=True)
class Attachment:
    filename: str | None
    content_type: str


@dataclass(frozen=True)
class ParsedEmail:
    fingerprint: str
    message_id: str | None
    in_reply_to: str | None
    references: str | None
    subject: str | None
    sender: str | None
    recipients: str | None
    sent_at: str | None
    plain_text: str | None
    attachments: tuple[Attachment, ...]


def parse_email(raw: bytes) -> ParsedEmail:
    """Return metadata and plain text. Missing or invalid dates remain unknown."""
    if len(raw) > MAX_EMAIL_BYTES:
        raise ValueError("Email exceeds the 5 MiB starter input limit.")
    message = BytesParser(policy=policy.default).parsebytes(raw)

    def header(name: str) -> str | None:
        value = message.get(name)
        return str(value) if value is not None else None

    sent_at: datetime | None = None
    date_header = header("Date")
    if date_header:
        try:
            sent_at = parsedate_to_datetime(date_header)
        except (ValueError, TypeError, OverflowError):
            pass

    plain_part = message.get_body(preferencelist=("plain",))
    text = None
    if plain_part is not None:
        try:
            content = plain_part.get_content(errors="replace")
            if isinstance(content, str):
                text = content.strip()
        except (LookupError, UnicodeError):
            pass

    attachments = tuple(
        Attachment(part.get_filename(), part.get_content_type())
        for part in message.walk()
        if part.get_content_disposition() == "attachment"
    )

    return ParsedEmail(
        fingerprint=sha256(raw).hexdigest(),
        message_id=header("Message-ID"),
        in_reply_to=header("In-Reply-To"),
        references=header("References"),
        subject=header("Subject"),
        sender=header("From"),
        recipients=header("To"),
        sent_at=sent_at.isoformat() if sent_at is not None else None,
        plain_text=text,
        attachments=attachments,
    )
