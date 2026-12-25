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
