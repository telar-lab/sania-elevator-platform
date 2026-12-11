# Delivery & Acceptance Framework

- Status: Initial framework; release-specific criteria pending PRD
- Version: 0.1

## Approval gates

| Gate | Required evidence | Approval |
|---|---|---|
| Discovery exit | Business findings, requirements register, open questions, risks | Client sponsor + project lead |
| PRD baseline | Functional/non-functional requirements, priorities, MVP, exclusions | Authorized client approver |
| Architecture baseline | Decisions, integration design, security approach | Technical lead + client where business impact exists |
| UX/UI baseline | Approved journeys, responsive screens, content direction | Client product/business owner |
| Release candidate | Test results, defect status, security checks, deployment plan | Project team |
| UAT acceptance | Agreed scenarios executed and results recorded | Authorized client representatives |
| Production readiness | Monitoring, backups, access, domain, SSL, support and rollback plan | Project owner + client |
| Handover | Admin guidance, technical docs, ownership and support process | Client and delivery lead |

## Requirement-level acceptance
Each approved functional requirement must have observable criteria describing actor/permissions, preconditions, action/workflow, expected result, validation/error cases, notifications/audit history, and responsive behavior where applicable.

## Quality dimensions
Evaluate as relevant: functional correctness, authorization, data validation/integrity, security/privacy, performance/reliability, responsive behavior/accessibility, browser compatibility, SEO/content correctness, integration failure/recovery, backup/restore readiness.

## Defect severity
- Blocker: prevents release or causes critical security/data-integrity failure.
- Critical: core business journey unusable with no acceptable workaround.
- Major: important function impaired; workaround may exist.
- Minor: limited defect with low business impact.
- Cosmetic: visual/wording issue without material functional impact.

Release thresholds and accepted exceptions must be agreed before UAT.

## UAT
UAT scenarios must reflect real client-approved workflows and representative test data. Client nominates testers and an authorized acceptance owner. Sign-off records tested build/version, scenarios, defects, exceptions and decision.

## Production readiness
Verify approved release artifact; production configuration; domain/DNS/TLS/email as applicable; least-privilege access; secure secrets; backups and restore test; monitoring/logging/alert ownership; migration/import validation if applicable; rollback plan; support/incident process; client acceptance and launch authorization.
