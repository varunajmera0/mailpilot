# MailPilot

A local-first personal email intelligence and action management project. It turns messages into organized information, evidence-backed actions and reminders, and is an incremental learning project for applied AI and forward-deployed engineering.

**Status:** V0 foundation. This first milestone parses local synthetic EML files; AI, live mailbox access, persistence and reminders are not implemented yet.

## Why MailPilot?

An inbox stores messages. MailPilot will maintain the information that matters across them: orders, appointments, renewals, documents and pending commitments. A rescheduled interview should update its existing reminder, not produce a second one.

## Run the starter

Python 3.11+; no third-party dependencies.

From the repository root:

```sh
python3 -m unittest discover -s tests -v
python3 -m mailpilot fixtures/emails/interview.eml
```

The CLI reads one local EML file and prints parsed message metadata and its plain-text body as JSON. It does not fetch remote content, execute HTML, read a mailbox or save attachments. Use the synthetic fixtures in this repository; real email content is sensitive and should never be copied into the repository, issue reports, or traces.

## Documentation

- [Product requirements](docs/PRD.md)
- [Learning and implementation roadmap](docs/ROADMAP.md)
- [Security and privacy boundaries](SECURITY.md)

## Next milestone

Lesson 2: understand MIME, headers, message identity and thread relationships. Then introduce local persistence, rule-based classification and a deterministic baseline before LLMs.

The project is intended to become freely available and open source. A license will be selected explicitly before accepting external contributions.
