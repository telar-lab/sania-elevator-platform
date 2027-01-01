# Sania Elevator Digital Platform

Official project repository for discovery, design, development, verification, deployment, and support of Sania Elevator's digital platform.

**Status:** Project Initiation & Business Discovery  
**Owner:** Telar Otragh Lab  
**Visibility:** Private  
**Scope status:** Candidate capabilities only; MVP, technology, price, and timeline are pending discovery and approval.

## Initial direction
Corporate website, product catalog, e-commerce/order workflows, CRM, and administration panel. These are starting points for discovery, not a fully approved specification.

## Non-negotiable discovery boundaries
- Existing financial/accounting software is not being replaced.
- Financial software questions are limited to product/vendor, deployment type, and documented integration options for a possible future, separately approved integration.
- Do not request accounting reports, bank details, credentials, customer balances, transaction records, or confidential financial data.
- Do not audit existing client infrastructure or systems. The project team proposes target infrastructure; collect only domain, organizational email, brand/content assets, and hosting/data-location restrictions.
- Do not assume Sania offers typical industry products or services until the client confirms them.
- No fixed price, delivery date, or implementation commitment before discovery, MVP definition, and estimation.

## Start here
- [Project Charter](docs/00-governance/project-charter.md)
- [Discovery Plan](docs/01-discovery/discovery-plan.md)
- [Client Questionnaire — Persian (for Sania)](docs/01-discovery/client-discovery-questionnaire.fa.md)
- [Client Questionnaire — English](docs/01-discovery/client-discovery-questionnaire.md)
- [Persian Cover Message](docs/01-discovery/client-cover-message.fa.md)
- [Requirements Register](docs/01-discovery/requirements-register.md)
- [Architecture Baseline](docs/03-architecture/architecture-baseline.md)
- [Data Handling Rules](docs/07-security/data-handling.md)
- [Decision Log](docs/00-governance/decision-log.md)
- [Risk Register](docs/00-governance/risk-register.md)
- [Acceptance Framework](docs/09-delivery/acceptance-framework.md)

## Documentation rules
Use Markdown. Distinguish Confirmed, Proposed, Assumption, Open Question, and Out of Scope. Record source/evidence, owner, date, and approval for decisions and requirements. Never commit passwords, tokens, private keys, payment credentials, or confidential personal/financial records.

## Delivery lifecycle
Discovery → Requirements & PRD → MVP approval → Architecture & UX/UI → Implementation → QA/UAT → Production readiness → Deployment → Support.

## Company Project Operations
- Company Portfolio: https://app.notion.com/p/448b73a448ec814d89b9c01be3315fc4.
- GitHub Discovery Project: NOT CREATED / NOT VERIFIED; see Engineering System Issue #58.

## Project continuity and AI handoff
- [Repository-wide contributor instructions](AGENTS.md)
- [Pull request template](.github/PULL_REQUEST_TEMPLATE.md)
The Git repository is the canonical source of truth. Every human or AI contributor must follow central [ACDP-01](https://github.com/telar-lab/engineering-system/blob/main/docs/35-autonomous-continuous-development.md), [POL-20](https://github.com/telar-lab/engineering-system/blob/main/docs/31-agent-operating-and-api-efficiency.md) and [POL-21](https://github.com/telar-lab/engineering-system/blob/main/docs/34-project-operations-management.md), then read these project records first:
- [Project Context](docs/00-governance/project-context.md)
- [AI Agent Handoff — mandatory](docs/00-governance/ai-agent-handoff.md)
- [Current Project Status](docs/00-governance/project-status.md)
- [Event Log](docs/00-governance/event-log.md)
- [Documentation Policy](docs/00-governance/documentation-policy.md)
- [AI Change Protocol](docs/00-governance/ai-change-protocol.md)
- [Session Handoff Checklist](docs/00-governance/session-handoff-checklist.md)

## Discovery reference inputs (proposed, not approved)
- [KONE and Schindler Reference Benchmark](docs/01-discovery/reference-benchmark.md)
- [UX/UI Direction](docs/01-discovery/ux-ui-direction.md)
- [Preliminary Sitemap](docs/01-discovery/preliminary-sitemap.md)

All reference inputs remain Proposed until validated against Sania's actual business and approved by the client. See project status and decision log.


## CI execution
All project validation runs through GitHub Actions on GitHub-hosted standard runners. The repository is intentionally kept private because it contains client-confidential discovery context; no local or self-hosted runner is permitted. The current workflow validates documentation only until the client approves the MVP and technology stack.
