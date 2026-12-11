# Architecture Baseline — Discovery Stage

- Status: Principles only; no technology stack or deployment topology approved
- Version: 0.1

## Decision rule
Do not select frameworks, databases, hosting providers, or deployment topology solely from familiarity. Validate requirements, team capability, integration constraints, expected scale, security obligations, and operating budget first.

## Candidate capabilities
- Public website and content management
- Product information/catalog
- Inquiry, quotation, cart, checkout and order management
- Customer and lead records / CRM
- Administration and role-based access
- Notifications and external integrations
- Optional operational modules only if validated

These are areas to evaluate, not a commitment to implement all of them.

## Principles
1. Modular boundaries and clear business-capability ownership.
2. Secure-by-default authentication, authorization and session handling.
3. Least-privilege roles and permissions.
4. Server-side validation of business-critical inputs.
5. Audit trail for sensitive administrative/business actions.
6. Documented APIs and explicit integration contracts.
7. Data minimization and appropriate retention.
8. Separate development, staging and production environments.
9. Automated checks and repeatable deployment.
10. Backups and tested recovery before production.
11. Accessibility, responsive behavior, performance and SEO considered early.
12. Avoid premature microservices and unnecessary infrastructure complexity.

## Discovery questions
- Expected public traffic and staff-user count?
- Which functions must work well on mobile browsers?
- Multiple branches, warehouses, legal entities or currencies?
- Which external providers are mandatory (payment, SMS, shipping, email, maps)?
- Any data-location or hosting constraints?
- Availability, recovery and support expectations?
- Product-data volume and update frequency?
- Multilingual content?
- Which systems, if any, must exchange data with the new platform?

## Integration policy
Every integration needs a business purpose/owner, provider and product version, documented API or supported method, data exchanged/direction, authentication and secret-handling method, error/retry/rate-limit behavior, sandbox availability, cost/contractual dependencies, and explicit approval.

Financial software integration is a separate future assessment, not part of the current baseline.

## Decisions pending
Application architecture; frontend/backend technologies; database/data model; hosting region/topology; authentication; search/media/caching; integration mechanisms; monitoring/logging/backup/recovery targets.

Record accepted decisions as individual ADRs when evidence is available.
