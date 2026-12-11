# Requirements Register

- Status: Initial template; no client requirements baselined
- Version: 0.1

This is the source of truth for discovered and approved requirements. Examples and assumptions are not confirmed requirements.

## Status vocabulary
- Proposed — raised, not validated.
- Needs clarification — insufficient detail or conflicting information.
- Validated — supported by client evidence and understood.
- Approved — authorized client stakeholder approved it for defined scope.
- Deferred — valid need postponed.
- Rejected — explicitly not included.
- Implemented / Verified — delivery and test evidence linked.

## Priority vocabulary
- Must — required for agreed release or critical business obligation.
- Should — important, but release can proceed without it.
- Could — useful enhancement if capacity permits.
- Won't this release — explicitly excluded from current release.

Priority must be confirmed with the client, not inferred from mention frequency.

## Requirement record template
| Field | Value |
|---|---|
| ID | SAN-REQ-XXX |
| Title | |
| Description / expected outcome | |
| Type | Business / Functional / Non-functional / Integration / Content / Constraint |
| User / stakeholder | |
| Business rationale | |
| Source / evidence | E1–E5; respondent and date |
| Priority | Must / Should / Could / Won't this release |
| Status | Proposed / Needs clarification / Validated / Approved / Deferred / Rejected |
| Acceptance criteria | |
| Dependencies | |
| Risks / privacy considerations | |
| Related design / issue / test | |
| Approver and approval date | |

## Initial candidates — not approved requirements
| Candidate ID | Topic | Validation question | Status |
|---|---|---|---|
| SAN-CAND-001 | Corporate website | Which audiences, pages, languages and conversion goals? | Proposed |
| SAN-CAND-002 | Product catalog | Which actual Sania products and attributes must be published? | Proposed |
| SAN-CAND-003 | Online commerce | Is direct checkout appropriate or are inquiry/quotation workflows required? | Proposed |
| SAN-CAND-004 | CRM | Which lead/customer lifecycle and staff workflows are needed? | Proposed |
| SAN-CAND-005 | Admin panel | Which roles, permissions and managed records are needed? | Proposed |
| SAN-CAND-006 | Financial software | Is future limited integration worth assessing? | Open question |
| SAN-CAND-007 | Operational modules | Are inventory, production, installation or after-sales workflows actually in scope? | Open question |

## Traceability
Approved requirements must link to PRD section, UX/UI flow or architecture decision, implementation issue/PR, test case and verification evidence, and UAT result.

Do not delete rejected/deferred records; preserve rationale and decision history.
