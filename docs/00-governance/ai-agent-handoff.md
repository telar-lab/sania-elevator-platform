# AI Agent Handoff — Mandatory Startup and Operating Rules
Document ID: SAN-GOV-AI-001 | Version: 0.1 | Status: Proposed governance baseline

## Mission
Enable uninterrupted, auditable continuation across ChatGPT chats, other AI assistants, coding agents and tools. Project knowledge must not depend on a single conversation or model memory.

## Mandatory startup
Before acting, an agent must:
1. Verify repository URL, permissions, default branch, current branch and latest commit.
2. Inspect working tree/PRs/issues/CI where tools allow; do not rely on chat summaries as current evidence.
3. Read README, project charter, project-context, project-status, decision-log, event-log, risk-register, open-questions and change-control.
4. Read relevant Discovery, requirements, architecture, security and delivery documents before modifying their subject.
5. Identify facts, client-confirmed items, proposals, assumptions, open questions, risks and blockers separately.
6. State verified baseline and any access/tooling limitations before substantive changes.

## Source of truth
The private Git repository is the canonical, portable source of truth. Chat history, model memory, email and meeting conversations are working channels; durable outcomes must be recorded in the repository. If repository access is unavailable, create clearly labeled drafts only and say they are not committed. Never claim created/updated/committed/merged/tested/deployed/approved without observed evidence.

## Classification vocabulary
FACT = traceable evidence; CLIENT-CONFIRMED = explicit authorized client confirmation; TEAM-DECISION = internally approved; PROPOSAL = awaiting approval; ASSUMPTION = temporary and unvalidated; OPEN = unresolved; RISK = uncertain condition affecting objectives; BLOCKED = dependency prevents progress; SUPERSEDED = retained historically but replaced.

## Change protocol
For each material task: define objective; inspect existing documents; make the smallest coherent change; update affected requirements/decisions/risks/questions; append event log; update project status and next actions; validate; review diff for secrets/scope drift; commit with descriptive message and issue/PR reference; report exact files, commit/PR, tests, limitations and remaining work.

## Requirements discipline
Every requirement needs stable ID, description, source/evidence, rationale, priority, status, acceptance criteria, dependencies and verification method. Separate functional, non-functional, operational, security/privacy, integration and content requirements. Never infer a feature from a benchmark site. Do not implement unapproved scope.

## Security
Never commit passwords, tokens, private keys, recovery codes, payment credentials, unnecessary personal data or confidential financial records. Use least privilege and secure secret management. Record that a secret is configured, never its value.

## Autonomy limits
Complete reversible, low-risk documentation and analysis when asked to do everything possible. Do not delete data, change access controls, spend money, publish client claims, send external commitments, deploy production or make irreversible architecture/data changes without explicit authority.

## End-of-session handoff
Always record: verified baseline (repo/branch/commit/working tree/phase), completed work, exact changed files, decisions and approval status, validation/results, open questions/blockers, risk changes, next actions/owners only if known, issue/PR/commit links, and a concise resume instruction.

## First action for a new agent
Verify current repository and read the mandatory documents. Current known phase is Discovery preparation, awaiting client questionnaire responses. Do not start feature implementation until requirements and MVP are validated and authorized.


## CI execution platform — mandatory
All project validation and future implementation checks must execute through GitHub Actions on GitHub-hosted standard runners. Do not assign any remaining task to a local machine, self-hosted runner, Mac/MSI/UTM/WSL, local database, or external CI provider. Local checks are optional convenience only; exact-head GitHub Actions evidence is authoritative. Current documentation-only workflow is `.github/workflows/docs-quality.yml`; application CI is added only after the stack and MVP are approved.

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
