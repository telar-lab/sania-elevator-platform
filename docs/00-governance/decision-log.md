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
