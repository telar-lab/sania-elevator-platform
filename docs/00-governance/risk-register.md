# Initial Risk Register

| ID | Risk | Likelihood | Impact | Mitigation / response | Owner | Status |
|---|---|---|---|---|---|---|
| SAN-R-001 | Incomplete or late business information delays analysis | Medium | High | Send questionnaire early; assign client contacts; track open questions | Project lead | Open |
| SAN-R-002 | Assumed industry workflows do not match Sania | Medium | High | Validate products, services and workflows with client evidence | Analyst | Open |
| SAN-R-003 | E-commerce is assumed where quotation-led sales fit better | Medium | High | Map real customer journeys; classify sales method by offering | Analyst | Open |
| SAN-R-004 | Product data/specifications/images are incomplete or not approved | High | Medium | Build content inventory and identify content owners | Client content owner | Open |
| SAN-R-005 | Optional operational modules expand scope without prioritization | Medium | High | Require evidence, MVP decision and change control | Project lead | Open |
| SAN-R-006 | Third-party integration constraints emerge late | Medium | High | Identify providers and documented capabilities; do not promise unverified integrations | Technical lead | Open |
| SAN-R-007 | Ownership of content, domain or approvals is unclear | Medium | Medium | Identify asset owners and authorized approvers | Client sponsor | Open |
| SAN-R-008 | Sensitive data/credentials are shared through unsuitable channels | Medium | High | Apply data-handling rules; request sanitized samples; secure exchange later | Project lead | Open |
| SAN-R-009 | Hosting/data-location constraints affect architecture | Low/Medium | High | Ask about constraints; assess target hosting during architecture | Technical lead | Open |
| SAN-R-010 | Commercial/delivery commitments made before scope is understood | Medium | High | Estimate after PRD/MVP and dependency review | Project owner | Open |

Ratings are preliminary working assessments, not measured probabilities. Reassess after discovery.

| SAN-R-011 | Main branch is currently unprotected, increasing risk of accidental direct changes | Medium | High | Native rulesets blocked by current private-repository plan/API access; keep repository private and enforce feature-branch + PR review manually; revisit if plan changes | Repository admin | Mitigating |
| SAN-R-012 | Project knowledge may be lost across chats/assistants if records are not updated | Medium | High | Enforce repository source of truth, event log, status and mandatory AI handoff checklist | Project lead | Mitigating |
| SAN-R-013 | Self-hosted runner compromise could expose repository or host resources if untrusted code or secrets are introduced | Medium | High | Keep runner repository-scoped and private; run trusted private-repository code only; no secrets or write permissions in smoke workflow; dedicated non-sudo Linux runner account; explicit timeout; review before expanding workflows | Repository admin / Engineering | Open |
