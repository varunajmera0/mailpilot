# Security and privacy

Mail content, attachments, extracted records, embeddings, tokens and traces may contain private data.

## V0 boundaries

- Parse synthetic .eml fixtures locally; no mailbox credentials, network calls or external model providers.
- Treat mail headers, bodies and attachments as untrusted input.
- Do not render HTML, fetch external URLs, execute embedded content, or save attachment files.
- Never commit real messages, exports, access tokens, client secrets, databases or model prompts containing private information.
- CLI output can contain private information when supplied with private input. Keep it local.
- Limit CLI input size. Parsing hostile MIME at scale will need additional resource controls and isolation.

## Before live integrations

- Obtain explicit consent and use least-privilege OAuth scopes; check provider rules, verification and assessment requirements.
- Encrypt credentials, isolate tenants and redact sensitive content from logs and tool traces.
- Define data retention, account disconnect, export and deletion behavior, including derived data.
- Do not train shared models on private user email.
- Require separate authorization and user confirmation for external actions; untrusted email content cannot authorize tools.
- Evaluate prompt injection, attachment abuse, data exfiltration, cross-tenant access and duplicate actions.
