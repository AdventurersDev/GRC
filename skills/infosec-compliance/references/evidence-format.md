# Fixed evidence package

Use these sections in this order. Never drop a section because its value is missing; write `Unknown`, `Not provided` or an explained `Not applicable`. Machine-readable skeleton: [evidence-record.json](../assets/evidence-record.json).

| Section | Required content |
| --- | --- |
| Identity | Package ID, version, status, created/updated time, preparer, reviewer, sensitivity |
| Scope | Organization, service/system or processing activity, environment, framework and engagement type (e.g. SOC 2 Type II, ISO 27001 stage 2), period or as-of date, timezone, category/scope statement |
| Requirement | Framework, edition, requirement ID (criterion / clause / Annex A control / article / CFR section / CCR section), verified source and locator; any paraphrase labelled as such; mapping rationale |
| Control | Organization control ID, objective/risk, actual description, performer, owner, reviewer, frequency/trigger, effective dates |
| Expected evidence | Artifact types, source systems, capture/export instructions, query/filter, time range, required metadata, acceptance conditions |
| Provenance | Evidence ID, original filename or authorized link, version, page/section/row/log ID, capture time, event time, exporter identity, collection method, transformations/redactions, hash if actually computed |
| Population | Definition, source, period, query, exclusions, record count, completeness reconciliation, reliability checks |
| Sample | Population size, sample size, selection method (and seed if used), selected IDs, time coverage, rationale, auditor guidance, limitations |
| Procedure | Test ID, repeatable steps, expected condition, design or operating test, performer, date |
| Results | Per-step observation with exact locator, items tested, deviations, missing items, contradictory facts |
| Assessment | Design, operation, evidence-sufficiency results; confidence and rationale |
| Exceptions | Gap ID, affected requirement/control/period/items, impact, root cause or Unknown, compensating-control evidence |
| Remediation | Action, owner, due date (with confirmation status), priority rationale, retest plan, retest evidence and result |
| Review | Reviewer, decision, timestamp, approval source. Never assume approval |

Dates and times: ISO 8601 with timezone where known. Keep the artifact capture time apart from the time the control occurred. A hash proves byte identity only, not authenticity or completeness. Never claim to have hashed a file or executed a test you did not.

## Evidence request

Request ID, linked control and requirement, exact artifact and fields, system/environment, time range, completeness checks, collection steps, acceptable redactions, owner, due date, acceptance conditions.

## Policy and procedure drafts

Start from the matching template in [policies/](../policies/README.md) when one exists, replacing every placeholder. Label `Draft`. Identify which framework requirements each section answers (with IDs), the approvals needed, the owner, review cadence and effective date placeholders. Keep proposed procedure separate from implemented fact. Cite the organization's existing material where reused. For ISO 27001, distinguish documented information "required" by the standard (e.g. scope 4.3, policy 5.2, risk assessment process 6.1.2, SoA 6.1.3(d), objectives 6.2, competence evidence 7.2, operational planning results 8.1, risk assessment/treatment results 8.2/8.3, monitoring results 9.1, internal audit programme and results 9.2, management review results 9.3, nonconformities and corrective actions 10.2) from documents the organization chooses to keep.

## Activity reviews

For short activity-review requests use [activity review template](../assets/activity-review-template.md) with [evidence intake](evidence-intake.md).
