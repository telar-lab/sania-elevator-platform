# Decision Log

Record decisions affecting scope, architecture, security, delivery, or commercial commitments.

## Record template
- ID: SAN-DEC-XXX or SAN-ADR-XXX
- Date:
- Status: Proposed / Accepted / Superseded / Rejected
- Decision owner / approver:
- Context:
- Options considered:
- Decision:
- Rationale:
- Consequences / trade-offs:
- Related requirements / documents:

## Initial decisions and constraints

### SAN-DEC-001 — Dedicated project repository
- Status: Confirmed
- Decision: Use private repository `telar-lab/sania-elevator-platform` as project source-controlled workspace.
- Rationale: Keep this client project isolated from other products and projects.

### SAN-DEC-002 — Discovery before baseline scope and estimate
- Status: Confirmed
- Decision: No fixed delivery estimate, final MVP, or binding price until discovery, requirement validation, and estimation.
- Rationale: Business workflows and needs are not sufficiently documented yet.

### SAN-DEC-003 — Existing financial software is not replaced
- Status: Confirmed constraint
- Decision: Current financial/accounting software remains outside replacement scope. Identify only product/vendor, deployment type, and documented integration options for possible future assessment.
- Rationale: Client says it does not currently need a new financial system.

### SAN-DEC-004 — No existing-infrastructure audit
- Status: Confirmed constraint
- Decision: Do not audit current infrastructure or systems. Project team proposes target infrastructure; collect only domain, email, brand/content assets, and hosting/data-location restrictions.
- Rationale: Engagement is to design and develop a new platform, not audit existing systems.

### SAN-DEC-005 — Validate industry-specific assumptions
- Status: Confirmed constraint
- Decision: Do not represent common elevator-industry products, services, or workflows as Sania's actual offerings until confirmed.
- Rationale: Prevent false scope and incorrect product modeling.

### SAN-DEC-006 — Modular scope candidates
- Status: Proposed
- Decision: Evaluate website, catalog, e-commerce, CRM and admin as initial candidates; determine exact boundaries and release priority through discovery.
- Approval: Client review pending.

## Additional governance decisions and constraints (2026-12-11)

### SAN-DEC-007 — Repository is canonical project source of truth
- Status: Confirmed by project owner
- Decision: Durable project knowledge, decisions, reports, handoffs and change history must be recorded in this repository so work can continue across chats and AI assistants.
- Rationale: Avoid dependence on individual chat context or model memory.

### SAN-DEC-008 — AI handoff and documentation governance
- Status: Proposed baseline for team adoption
- Decision: Require startup reading, evidence classification, change logging, end-of-session handoff and no fabricated execution claims as defined in `ai-agent-handoff.md` and `documentation-policy.md`.
- Approval: Internal adoption/review pending.

### SAN-DEC-009 — Reference benchmark is not product scope
- Status: Confirmed constraint
- Decision: KONE and Schindler are UX/information-architecture references only. Their product/service capabilities must not be attributed to Sania.
- Rationale: Prevent unsupported assumptions and scope drift.

### SAN-DEC-010 — Branch protection unavailable through current private-repository plan/access
- Status: Blocked — compensating process adopted
- Decision: Main remains unprotected. GitHub Rulesets API returned HTTP 403 with the explicit message “Upgrade to GitHub Pro or make this repository public”. The repository must remain private; do not make it public to obtain rulesets. The connected integration also cannot read the legacy branch-protection endpoint (403 Resource not accessible by integration). Until plan/access changes, use feature branches, draft PRs, review before merge, and restrict direct write access to trusted maintainers.
- Evidence: GitHub branches/main, repository rulesets endpoint and branch protection endpoint responses.
