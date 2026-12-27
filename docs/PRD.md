# Product requirements — V0 and target vision

## Problem

Important facts and responsibilities are spread across messages and change as new messages arrive. Users should not have to search the inbox repeatedly to know what still requires attention.

## Personas

- Individual managing personal commitments, orders, travel and renewals.
- Job seeker managing applications and interviews.
- Busy professional managing replies and follow-ups.

These are hypotheses; validate with volunteer users before broad launch.

## Core distinctions

- Category: what a message is about (career, shopping, travel, bills, subscriptions, etc.).
- Entity: the real-world item, such as a booking, invoice or interview.
- Action: something a user may need to do, separate from the entity.
- Deadline: when the action is due; distinct from a future event's start time.
- State: the best currently supported status, with source message identifiers and change history.

## Milestones and acceptance criteria

### V0 foundation (initial parser)
- Import one synthetic EML locally and expose subject, sender, recipients, date, message ID, reply references, plain text and attachment metadata.
- Prefer the plain-text body; don't render HTML or execute attachment content.
- Missing fields remain unknown rather than fabricated.
- Preserve timezone-aware timestamps if supplied. Never infer a missing offset.
- Unit tests cover plain, multipart, encoded headers and malformed or missing dates.

### V0 completion (planned)
- Persist messages idempotently in SQLite.
- Classify into career, shopping, travel, subscription, bills, promotions or unknown using an inspectable rules baseline.
- Extract simple explicit entities and actions from controlled fixtures.
- Display open tasks sorted deterministically by urgency and user preference.
- Link each extracted claim and action to its source.
- Treat ambiguous matches as requiring review; no duplicate reminders on a clearly identified reschedule.
- When payment or cancellation is confirmed for the same entity, close its obsolete action.

### Later
- LLM extraction and validation; user-defined categories.
- Retrieval, RAG, attachment intelligence, durable monitoring and user-approved actions.
- Gmail/Outlook only after consent, privacy and provider compliance are addressed.
- Notifications, local-first self-hosting, production evaluation and operational readiness.

## Out of scope for the first PR

Live mailbox connections, authentication, database persistence, frontend, automated reminders, hosted LLMs and agent orchestration. No email sending or modification.
