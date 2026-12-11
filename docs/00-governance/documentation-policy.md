# Documentation and Knowledge Management Policy
Document ID: SAN-GOV-DOC-001 | Version: 0.1 | Status: Proposed

## Objective
Make project knowledge complete, traceable, portable, searchable and usable by any authorized team member or AI assistant.

## What must be recorded
Capture durable outcomes of material client requests/responses, meetings/interviews, decisions, requirements/acceptance criteria, assumptions/constraints/dependencies/exclusions, risks/issues/blockers, architecture/technology decisions, UX/UI decisions/reviews, implementation changes/tests/defects, deployments/incidents/releases/rollbacks, estimates/scope changes/approvals and AI recommendations that influence the project.

Do not record trivial conversational noise. Record the decision, evidence, outcome and follow-up rather than every sentence.

## Record metadata
Each significant record should include stable ID, title/type, status, version, created/updated dates, author or responsible role if known, source/evidence, related requirements/decisions/issues/documents and change history.

## Status vocabulary
Draft; Proposed; In Review; Approved; Rejected; Superseded; Blocked; Completed; Archived. Prepared is not approved. Reported complete is not verified.

## Naming/versioning
Use lowercase kebab-case filenames and stable IDs (e.g. SAN-REQ-001). Use 0.x for drafts and 1.0 for an approved baseline. Increment versions deliberately. Avoid duplicate final-final files. Preserve historical decisions and append-only event records.

## Evidence and traceability
Every client-derived requirement points to a questionnaire response, confirmed interview note, client document/section or explicit approval. Approved requirements trace to business objective, user/process, acceptance criteria, design, implementation task and verification evidence.

## Documentation is part of completion
A material task is incomplete until affected specifications/registers, event log, status/next actions and relevant issue/PR/commit/test evidence are updated.

## Confidentiality
Classify information as Public, Internal, Client Confidential or Restricted. Keep sensitive source documents access-controlled. Never commit secrets, unnecessary personal data or confidential financial records. Apply data minimization and least privilege.

## Review and archive
Review status, open questions and risks at each milestone. Superseded records remain available for audit unless retention rules require otherwise. Archive obsolete content with status rather than silently deleting useful history.
