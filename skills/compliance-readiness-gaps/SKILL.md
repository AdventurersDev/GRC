---
name: compliance-readiness-gaps
description: Assess compliance readiness across many controls or requirements for SOC 2, ISO 27001, GDPR, HIPAA, EU AI Act or CCPA; run a gap analysis; review a Statement of Applicability; build a prioritized remediation plan, roadmap or auditor request list; or report coverage across several frameworks. Use for portfolio-level audit or certification preparation and status reporting; use compliance-evaluate-evidence for a single artifact.
---

# Readiness & Gaps

Read from `../infosec-compliance/references/`: shared-workflow.md, organization-context.md, evaluation-rules.md, grc-sources.md, grc-platform-playbook.md (pull requirement, control and test status from a connected platform first), crosswalk.md, and every framework file in scope. Use `../infosec-compliance/assets/gap-register-template.md` for the register. Read original records for every substantive finding.

1. **Establish scope per framework:** edition, applicability basis and role, system boundary, active controls, categories or SoA, audit/certification period and as-of date. Keep archived controls separate and explain exclusions. Mark unconfirmed scope as Proposed.
2. **Build the requirement inventory** from the full catalog in `../infosec-compliance/catalogs/` (every SOC 2 criterion in the selected categories, every GDPR obligation article, all ISO 27001 clauses and Annex A controls, every HIPAA/CCPA requirement, every applicable AI Act obligation) and reconcile it with any organization catalog or GRC export. Use `control-library.md` to propose controls for unmapped requirements. For ISO 27001 include clauses 4–10, not only Annex A. For the laws, include legal-only duties (notices, rights, registration, authority notifications) that have no security control.
3. **Trace coverage:** requirement → control → policy → evidence → test → finding. Use compliance-evaluate-evidence for artifact-level tests where needed; untested items are `Not assessed`. Keep GRC-reported readiness separate from independently assessed status.
4. **Find gaps:** missing or unmapped controls, missing/partial/stale evidence, period gaps, unresolved references, operating exceptions, missing owners, unconfirmed applicability. Classify each as design gap, control failure, evidence gap or scope gap. Reconcile source conflicts; do not infer a pass or a failure.
5. **Write the position.** For each open gap, give the strongest accurate status using `../infosec-compliance/references/defensible-framing.md` (implemented / partial / planned / risk accepted), and hand auditor- or customer-facing wording to compliance-position-gaps.
6. **Prioritize** by regulatory deadline (check framework "status as of" notes and verify dates that drive priority), exposure, impact, recurrence, commitments and audit timing.
7. **Register:** stable gap ID, framework, requirement, control, source, problem, type, impact, priority rationale, action, owner, due date, dependency, acceptance condition, retest evidence, status. Unknown owners/dates stay Unknown or Proposed.
8. **Multi-framework:** when the same fix closes gaps in several frameworks, say so with the crosswalk link type, but keep each framework's coverage figures and conclusions separate.
9. **Percentages:** only with numerator, denominator, exclusions, as-of date and exact meaning. Missing evidence never counts as compliant; archived controls never count as active. GRC flags alone cannot establish readiness.

Deliver: a short readiness summary per framework, a coverage table, the prioritized remediation register, an auditor/assessor request list when asked, and next actions. Status work is read-only; it does not change source records, GRC statuses or documents.
