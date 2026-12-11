# Data Handling & Security Rules

- Status: Project working rules
- Version: 0.1

## Discovery data minimization
Collect only information needed to understand business requirements and design the platform. Prefer process descriptions and sanitized examples over real customer records.

## Do not request or store during discovery
- Passwords, API keys, access tokens, private keys, recovery codes, hosting credentials.
- Bank account/card details or payment credentials.
- Accounting reports, financial statements, transaction exports, customer balances, payroll details.
- Unnecessary identity documents or sensitive personal data.
- Real customer/contact datasets when anonymized examples are sufficient.

Financial-software questions are limited to product name, vendor, deployment type, and whether documented integration options exist.

## Client-provided files
- Confirm the client is authorized to share each file.
- Obtain publication approval for logos, photos, testimonials, project references and marketing content.
- Request redacted/anonymized samples where possible.
- Restrict access to project members who need the material.
- Do not commit confidential client files or personal data to Git.
- Use approved private storage for working materials; repository should contain specifications and non-sensitive documentation.
- Record source, owner, permitted use, and deletion/retention instructions.

## Credentials and integrations
Request credentials only when implementation requires them, after provider and environment are known. Exchange via approved secret manager or secure channel. Never place secrets in source code, issues, chat transcripts, or repository files.

Use sandbox credentials and test accounts where available. Production credentials must be separately controlled and never reused in development.

## Privacy by design
During requirements and architecture determine personal-data categories/purposes, applicable notices/consent, user-rights handling, retention/deletion, access controls/audit needs, processors/transfers, backup and incident response. Identify applicable legal obligations with the client and qualified advisers where needed.

## Accidental disclosure
1. Do not copy sensitive information into the repository or other documents.
2. Restrict access and notify the project lead through an appropriate channel.
3. Arrange secure deletion or credential rotation where applicable.
4. Record the incident and corrective action without reproducing the secret.
