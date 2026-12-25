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
