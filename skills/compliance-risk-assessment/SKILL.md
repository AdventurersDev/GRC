---
name: compliance-risk-assessment
description: Run or review security and privacy risk and impact assessments - ISO 27001 risk assessment and treatment plan, SOC 2 CC3 risk assessment, GDPR DPIA, HIPAA security risk analysis, CCPA risk assessment, EU AI Act risk management and fundamental rights impact assessment (FRIA). Use when asked to assess risk, build or update a risk register, decide if a DPIA or FRIA is needed, or review an existing assessment.
---

# Risk & Impact Assessments

Read from `../infosec-compliance/references/`: shared-workflow.md, organization-context.md, grc-platform-playbook.md (risk registers from a connected platform), evaluation-rules.md and the framework file(s) in scope. Read the organization's existing risk methodology and register first; reuse its scales and IDs. Use `../infosec-compliance/catalogs/control-library.md` to propose treatments and `../infosec-compliance/policies/riskassessmentpolicy.md` as a methodology template when none exists.

## 1. Pick the assessment type

| Need | Framework anchor | Trigger |
| --- | --- | --- |
| ISMS information security risk assessment and treatment | ISO 27001 6.1.2, 6.1.3, 8.2, 8.3 | Planned intervals and significant change |
| Entity risk assessment | SOC 2 CC3.1–CC3.4, CC9 | At least annually and on significant change, per the organization's control |
| Data protection impact assessment | GDPR Art. 35 | Processing likely to result in high risk; check the national DPIA list and EDPB criteria (two or more criteria usually means a DPIA) |
| Security risk analysis | HIPAA 164.308(a)(1)(ii)(A)–(B) | Enterprise-wide across all ePHI; update on change |
| Risk assessment | CCPA regs (Art. 10) | Before processing presenting significant risk (selling/sharing, sensitive PI, ADMT for significant decisions, certain profiling or training) |
| AI risk management system | EU AI Act Art. 9 | Providers of high-risk systems, across the lifecycle |
| Fundamental rights impact assessment | EU AI Act Art. 27 | Specified deployers of high-risk systems before first use |

One exercise can feed several, but each has required content; produce a per-framework section or annex rather than one blended score.

## 2. Method

1. **Scope and context:** system, processing activity or AI system; data categories; data flows; roles; interested parties; existing controls. Mark unknowns.
2. **Identify:** assets/data and threats/vulnerabilities for security risk; harms to individuals for DPIA/CCPA/FRIA (discrimination, loss of control, financial loss, chilling effects); AI-specific hazards (bias, drift, misuse, lack of oversight) for AI Act.
3. **Analyse:** likelihood and impact on the organization's scale. If none exists, propose a simple documented scale and label it Proposed. Record the reasoning, not just the score.
4. **Evaluate** against the organization's risk acceptance criteria (ISO 27001 requires these to be defined).
5. **Treat:** mitigate, avoid, transfer, accept. Link each treatment to controls (and for ISO, to SoA entries). Residual risk needs named owner acceptance. A DPIA with high residual risk triggers prior consultation (GDPR Art. 36).
6. **Record required elements** (templates: `../infosec-compliance/templates/assessment-templates.md`): DPIA per Art. 35(7) (description, necessity and proportionality, risks, measures; DPO advice where appointed); CCPA risk assessment content per the regulations (purpose, categories, benefits vs negative impacts, safeguards, approver) with retention for attestation; FRIA per Art. 27(1) (process, period and frequency of use, affected groups, specific risks, human oversight, measures if risks materialise).
7. **Review triggers** and the next review date.

## Rules

- Never invent likelihoods, incident histories or control effectiveness. Use the organization's data or label estimates as such.
- Risk acceptance does not make a control effective; keep the gap and the approval (evaluation-rules.md).
- A template filled with generic threats is not a risk assessment. Tie each risk to the organization's actual assets, data and processes.

Deliver: the assessment (or review findings on an existing one), a risk register using `ORG-RISK-###` IDs where none exist, the treatment plan with owners and dates marked Confirmed/Proposed, and the per-framework content checklist showing what is complete and what is missing.
