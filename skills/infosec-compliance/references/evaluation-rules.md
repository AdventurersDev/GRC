# Evaluation rules

## Three independent assessments

- **Design:** `Supported` / `Gap identified` / `Not assessed`.
- **Operation:** `Supported for tested scope` / `Exceptions identified` / `Insufficient evidence` / `Not assessed`.
- **Evidence sufficiency:** `Sufficient for stated test` / `Partial` / `Missing` / `Unreliable`.

Proposed exclusions: `Not applicable — rationale pending approval`. Use `Not applicable — approved` only with cited accountable-owner approval and, where required, auditor/assessor alignment (for ISO 27001, the exclusion must also be justified in the Statement of Applicability). Never turn missing evidence into Not applicable.

**Overall internal readiness:** `Not assessed` / `Blocked by missing scope/evidence` / `Gaps identified` / `Ready for reviewer consideration`. The last requires supported design, operation supported for the stated tested scope, sufficient evidence, no unresolved material exception, and a disclosed scope limitation. It is not an audit opinion or certification.

**Human review status** is separate: `Pending` / `Approved` / `Rejected`, with the approval source.

**Artifact-level verdicts** (used in evidence tables, must agree with the statuses above): `Supported for stated scope` / `Partially supported` / `Not supported — exception` / `Unable to assess`.

## Evidence gates

For each artifact, record Supported / Gap / Unknown / Not applicable with a source-linked reason for: relevance to the exact control and requirement, provenance, source reliability, completeness, time coverage, accuracy/reconciliation, expected review/approval, consistency with other sources, reproducibility, integrity. Do not average gates into a score.

- Policies, interviews and unsigned narratives cannot prove operation alone.
- A screenshot can support point-in-time configuration if it shows system identity, date, the relevant settings and scope. It cannot alone prove operation across a period.
- System exports should keep query, filters, timestamps and population reconciliation.
- A management-built spreadsheet needs checks of its underlying source, transformations, completeness and accuracy.
- Contradictory or possibly altered records get explicit qualification, not an accusation.
- GRC platform flags (ready, has evidence, monitored, passing test) are metadata, not evidence. See [GRC sources](grc-sources.md).

## Period-based testing (SOC 2 Type II, ISO 27001 surveillance/recertification, CCPA cybersecurity audit)

Confirm the period and the actual control frequency first. List every expected occurrence (calendar- or event-driven), effective dates, control and system changes, and periods with no qualifying events. Reconcile expected vs observed. A zero-event claim needs corroborated population evidence and does not by itself show the control operated.

Document the full population and completeness checks before sampling. Use auditor-supplied sampling guidance when given; otherwise label the approach as a proposed internal readiness sample with rationale, period distribution and limits. Do not invent universal sample sizes, tolerable deviation rates or statistical assurance. Include high-risk items (privileged access, emergency changes, exception periods) alongside a representative selection; disclose selection bias. Keep selected IDs and test every one. Never swap out failing or missing samples.

A current setting does not prove historical configuration. Later remediation does not erase an earlier exception. A cloud provider's report does not prove the organization's own operation: check report scope, period, opinion, exceptions, bridge-letter coverage, shared-responsibility split, subservice treatment and the organization's complementary controls. A bridge letter is not independent testing.

## Framework-specific judgement

- **SOC 2:** criteria are outcomes; points of focus guide, they do not mandate. Type I supports design at a point in time only.
- **ISO 27001:** clauses 4–10 are all mandatory; Annex A controls are mandatory to *consider* via the risk treatment process and the SoA, not to implement wholesale. Evidence of the management system (risk assessment, SoA, internal audit, management review, corrective actions, objectives) matters as much as control evidence. Nonconformities are major or minor per the certification body's definitions.
- **GDPR:** accountability (Art. 5(2), 24) means the controller must be able to *demonstrate* compliance; documentation gaps are themselves findings. Legal basis, transparency and rights handling are tested per processing activity.
- **HIPAA:** there is no certification. Evaluate against the Security Rule standards and implementation specifications; "addressable" means assess and either implement, implement an equivalent, or document why neither is reasonable — never "optional". Risk analysis (164.308(a)(1)(ii)(A)) is the most-cited enforcement gap.
- **EU AI Act:** obligations depend on role and risk class; confirm both before testing. For high-risk systems, conformity assessment, technical documentation (Annex IV), QMS (Art. 17), logging and post-market monitoring are the evidence spine.
- **CCPA/CPRA:** test notices, rights-request handling (timelines, verification, response content), opt-out signals including Global Privacy Control, service-provider contract terms, and — where triggered — risk assessments, ADMT notices and cybersecurity audits against the CPPA regulations.

## Decision boundaries

| Situation | Conclusion |
| --- | --- |
| Missing owner, dates or scope | Record Unknown; withhold the affected conclusion |
| Policy only | Assess design where possible; operation `Insufficient evidence` |
| Partial period | Limit the conclusion to tested dates; list uncovered occurrences |
| Documented deviation | Operation `Exceptions identified`, even if fixed later |
| Unreconciled population | Evidence `Partial` or `Unreliable`; disclose sampling limits |
| Valid artifact for a different control | Does not count for the claimed control |
| Risk acceptance | Keep the gap and the approval; do not mark the control effective |
| Evidence gap under a law | Do not infer a legal violation from it |

Prioritize remediation by observed exposure, scope, recurrence, commitments, regulatory deadlines and impact. Separate control failures from evidence-collection gaps.

## Outcome defaults

The drafting baseline "No issues reported — draft assumption pending confirmation by the review owner" (see [evidence intake](evidence-intake.md)) never satisfies a gate, never suppresses contrary records and never covers future dates. Evaluation never uses a default outcome.
