# Repository Instructions for AI and Human Contributors

This repository is the canonical source of truth for the Sania Elevator Digital Platform. These instructions apply to every coding agent, AI assistant and human contributor.

## Mandatory first steps
1. Read `README.md`.
2. Read `docs/00-governance/ai-agent-handoff.md`.
3. Read `docs/00-governance/project-context.md` and `project-status.md`.
4. Read `decision-log.md`, `event-log.md`, `risk-register.md`, `change-control.md` and `docs/01-discovery/open-questions.md`.
5. Read the relevant requirements, architecture, security and delivery documents before changing them.
6. Verify current branch, latest commit, open PRs and working tree. Never treat a chat summary as proof of repository state.

## Project guardrails
- Do not invent Sania products, services, workflows, customers, credentials or capabilities.
- Treat KONE/Schindler materials and the preliminary sitemap/UX direction as reference proposals only.
- Do not replace the client's existing financial software.
- Do not request confidential financial records, bank data, passwords, API keys or credentials.
- Do not audit unrelated/existing client infrastructure; capture only relevant assets and target constraints.
- Do not choose final scope, MVP, stack, architecture, price or timeline before Discovery and approval.
- Do not modify Otragh or unrelated repositories while working on Sania.

## Change and documentation requirements
- Use a feature/docs branch; do not commit directly to `main`.
- Open a pull request for review. The repository currently has no enforced branch protection; follow this manual rule.
- Every material change must update relevant docs/registers and append an event-log entry.
- Keep facts, client-confirmed requirements, proposals, assumptions and open questions clearly separated.
- Record exact tests/validation and their results.
- Never claim an action was completed without verified tool evidence.
- Never commit secrets or unnecessary confidential/personal information.

## Completion report
At the end of each task, report exact files changed, branch/commit/PR, validation, decisions/status, unresolved questions, blockers and next action. Use `docs/00-governance/session-handoff-checklist.md`.


## CI execution platform
- All validation, documentation checks, and future application tests/builds must run through GitHub Actions on GitHub-hosted standard runners.
- No self-hosted runner, Mac/MSI/UTM/WSL, local service/database, or external CI provider may be an execution dependency.
- Local checks are optional convenience only; exact-head GitHub Actions evidence is authoritative.

## Mandatory read-first and autonomous execution — POL-20
- Follow central [POL-20](https://github.com/telar-lab/engineering-system/blob/main/docs/31-agent-operating-and-api-efficiency.md) and the [agent-operating-protocol Skill](https://github.com/telar-lab/engineering-system/blob/main/skills/agent-operating-protocol/SKILL.md) before material work.
- Read relevant central standards and Skills, then this repository's README, handoff, Project Context, Project Status, decision/event/risk/change records and relevant Discovery/requirements/architecture/security/delivery docs.
- Verify live repository, branch, Issue/PR and CI state when freshness matters; dated reports are snapshots.
- Search current conversation and project/central records before asking the owner to repeat information. Never ask for facts already documented.
- Execute safe, reversible work within approved project scope without routine confirmation. Ask only for material facts that cannot be retrieved or safely inferred.
- Preserve all Sania client-approval, scope, financial-data and infrastructure boundaries; POL-20 does not authorize implementation or client commitments.
- Prefer targeted reads and efficient API usage; avoid duplicate reads, purposeless polling and unbounded retries. Never expose token values.
- Report meaningful outcomes, blockers, risks and decisions concisely.


## Company Project Operations — POL-21 (2027-01-01)
- Company standard: [POL-21 — Project Operations & Portfolio Management](https://github.com/telar-lab/engineering-system/blob/main/docs/34-project-operations-management.md).
- Company Portfolio record: https://app.notion.com/p/448b73a448ec814d89b9c01be3315fc4.
- GitHub Project Discovery view: NOT CREATED / NOT VERIFIED; follow central Engineering System Issue #58: https://github.com/telar-lab/engineering-system/issues/58.
- GitHub Issue #1 remains the canonical Discovery work item. Do not duplicate discovery tasks in Notion or create feature issues before requirements/MVP are approved.
- Notion is a portfolio and continuity view only. GitHub Issues/PRs are the execution source of truth once work is authorized.
- Company weekly planning and two-week Iteration Review are defaults for authorized implementation work; Discovery remains gated by client responses and scope approval, not by a fabricated sprint commitment.
- Daily async updates should record confirmed evidence, unanswered questions, next discovery action and blockers on the canonical Issue/Discovery records.
- Do not expose private client discovery details in public/shared Projects. Keep repository private and do not change visibility or permissions as part of this adoption.

## ACDP-01 — Autonomous Continuous Discovery and Development

- Central protocol: [ACDP-01](https://github.com/telar-lab/engineering-system/blob/main/docs/35-autonomous-continuous-development.md), under [POL-20 v1.1.0](https://github.com/telar-lab/engineering-system/blob/main/docs/31-agent-operating-and-api-efficiency.md).
- After each Discovery Issue/decision/documentation task, refresh the canonical Issue #1, open decisions, dependencies and next-Ready queue; continue the next safe internal Discovery action without asking the owner to repeat the instruction.
- Keep one active Discovery workstream (WIP=1). Do not manufacture parallel tasks, duplicate Issue #1 or turn proposed reference inputs into approved requirements.
- Continue only reversible internal research, requirements organization, question refinement and documentation that do not require new client facts or create commitments.
- If the next action requires the client's response, identity/authority confirmation or approval, record the exact external dependency and stop that branch of work; do not invent answers, scope, MVP, stack, price, dates or estimates.
- The Discovery-only boundary remains controlling: no feature implementation, code architecture, payment/integration decisions, public client claims or delivery commitments until the authorized customer approves the scope.
- At each session boundary, record exact repository/branch/SHA, canonical Issue, decisions, unanswered questions, evidence and next safe action. Do not claim background or indefinite execution.
