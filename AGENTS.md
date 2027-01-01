# Repository Instructions for AI and Human Contributors

This repository is the canonical source of truth for the Sania Elevator Digital Platform. These instructions apply to every coding agent, AI assistant and human contributor.

## Mandatory read-first and autonomous execution — POL-20
- Follow the central [POL-20](https://github.com/telar-lab/engineering-system/blob/main/docs/31-agent-operating-and-api-efficiency.md) and [agent-operating-protocol Skill](https://github.com/telar-lab/engineering-system/blob/main/skills/agent-operating-protocol/SKILL.md) before material work; central adoption PR: [engineering-system #41](https://github.com/telar-lab/engineering-system/pull/41).
- Read relevant central standards and Skills, then this repository's README, handoff, Project Context, Project Status, decision/event/risk/change records and relevant Discovery/requirements/architecture/security/delivery docs.
- Verify live repository, branch, Issue/PR and CI state when freshness matters; dated reports are snapshots.
- Search current conversation and project/central records before asking the owner to repeat information. Never ask for facts already documented.
- Execute safe, reversible work within approved project scope without routine confirmation. Do not ask whether to continue after a clear instruction or narrate tool calls.
- Ask only for material facts that cannot be retrieved or safely inferred. Client-confirmed facts, MVP/scope approval and existing financial/infrastructure restrictions remain mandatory; POL-20 does not authorize implementation or client commitments.
- Prefer local Git/CLI and targeted reads; avoid unnecessary API/PAT calls, duplicate full reads, purposeless polling and unbounded retries. Respect provider limits and never expose token values.
- Report meaningful outcomes, blockers, risks and decisions concisely.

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

## Company Project Operations — POL-21 (2027-01-01)

- Company standard: [POL-21 — Project Operations & Portfolio Management](https://github.com/telar-lab/engineering-system/blob/main/docs/34-project-operations-management.md).
- Company Portfolio record: https://app.notion.com/p/448b73a448ec814d89b9c01be3315fc4.
- GitHub Project Discovery view: NOT CREATED / NOT VERIFIED; follow central Engineering System Issue #58: https://github.com/telar-lab/engineering-system/issues/58.
- GitHub Issue #1 remains the canonical Discovery work item. Do not duplicate discovery tasks in Notion or create feature issues before requirements/MVP are approved.
- Notion is a portfolio and continuity view only. GitHub Issues/PRs are the execution source of truth once work is authorized.
- Company weekly planning and two-week Iteration Review are defaults for authorized implementation work; Discovery remains gated by client responses and scope approval, not by a fabricated sprint commitment.
- Daily async updates should record confirmed evidence, unanswered questions, next discovery action and blockers on the canonical Issue/Discovery records.
- Do not expose private client discovery details in public/shared Projects. Keep repository private and do not change visibility or permissions as part of this adoption.
