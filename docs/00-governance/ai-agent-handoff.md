# AI Agent Handoff — Mandatory Startup and Operating Rules
Document ID: SAN-GOV-AI-001 | Version: 0.1 | Status: Proposed governance baseline

## Company-wide operating rule — POL-20
All assistants and contributors must follow the central [Agent Operating, Documentation-First and API Efficiency Standard](https://github.com/telar-lab/engineering-system/blob/main/docs/31-agent-operating-and-api-efficiency.md) and [agent-operating-protocol Skill](https://github.com/telar-lab/engineering-system/blob/main/skills/agent-operating-protocol/SKILL.md). Central adoption is tracked in [engineering-system PR #41](https://github.com/telar-lab/engineering-system/pull/41). Search existing conversation and records before asking the owner to repeat anything. Execute safe, reversible, in-scope work autonomously; do not pause for routine approval or narrate tool calls. Ask only for material missing facts that cannot be retrieved or safely inferred. Preserve all Sania client-approval, scope, financial-data and infrastructure boundaries. Use local Git/CLI and targeted reads where sufficient; avoid unnecessary API/PAT calls, duplicate reads, polling and unbounded retries. This local adoption is pending review/merge in [PR #5](https://github.com/telar-lab/sania-elevator-platform/pull/5); it does not imply project conformance.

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

## Company Project Operations — POL-21 (2027-01-01)

- Company standard: [POL-21 — Project Operations & Portfolio Management](https://github.com/telar-lab/engineering-system/blob/main/docs/34-project-operations-management.md).
- Company Portfolio record: https://app.notion.com/p/448b73a448ec814d89b9c01be3315fc4.
- GitHub Project Discovery view: NOT CREATED / NOT VERIFIED; follow central Engineering System Issue #58: https://github.com/telar-lab/engineering-system/issues/58.
- GitHub Issue #1 remains the canonical Discovery work item. Do not duplicate discovery tasks in Notion or create feature issues before requirements/MVP are approved.
- Notion is a portfolio and continuity view only. GitHub Issues/PRs are the execution source of truth once work is authorized.
- Company weekly planning and two-week Iteration Review are defaults for authorized implementation work; Discovery remains gated by client responses and scope approval, not by a fabricated sprint commitment.
- Daily async updates should record confirmed evidence, unanswered questions, next discovery action and blockers on the canonical Issue/Discovery records.
- Do not expose private client discovery details in public/shared Projects. Keep repository private and do not change visibility or permissions as part of this adoption.
