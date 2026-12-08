---
name: infosec-compliance
description: Information security and privacy compliance guidance for SOC 2, ISO/IEC 27001, GDPR, HIPAA, the EU AI Act and CCPA/CPRA, with full requirement catalogs, a mapped control library, Drata DCF controls and tests, and policy templates. Use when asked how a framework applies, what a control or requirement means, what evidence an auditor expects, how frameworks map to each other, or how to design a control or policy. Routes evidence drafting, evidence evaluation, readiness/gap work, source maintenance, risk and impact assessments, vendor reviews and incident/breach questions to the matching compliance-* sub-skill.
---

# Compliance Guidance (core)

This skill is the shared brain for the compliance plugin. Every compliance-* sub-skill reads its rules from here. Organization-specific facts (company scope, policies, control registers, GRC exports, people, systems) live outside this plugin; see [organization context](references/organization-context.md).

## Always load

1. [Shared workflow](references/shared-workflow.md): the fixed procedure, statuses and report shape.
2. [Organization context](references/organization-context.md): how to find the organization's scope, policies and controls before asking. Before any task that depends on organization facts, check for connected sources (shared workflow, step 0): a company knowledge base or "company brain", and any GRC platform such as Drata, Vanta or Secureframe. When a platform is connected, use its read-only operations as set out in the [GRC platform playbook](references/grc-platform-playbook.md).
3. The framework reference(s) the question touches, under `references/frameworks/`:
   - [SOC 2](references/frameworks/soc2.md)
   - [ISO/IEC 27001](references/frameworks/iso27001.md)
   - [GDPR](references/frameworks/gdpr.md)
   - [HIPAA](references/frameworks/hipaa.md)
   - [EU AI Act](references/frameworks/eu-ai-act.md)
   - [CCPA/CPRA](references/frameworks/ccpa.md)
4. [Cross-framework mapping](references/crosswalk.md) when more than one framework is in play or the user asks "does X also cover Y".

Load [evaluation rules](references/evaluation-rules.md), [evidence format](references/evidence-format.md) and [evidence intake](references/evidence-intake.md) only when evidence is being created or judged.

## Full catalogs (look up, don't recall)

Answer requirement-level questions from these catalogs rather than from memory. Each has a readable `.md` and a `.json` with the same content (search the JSON for exact IDs and full text).

| Catalog | Content |
| --- | --- |
| [soc2-criteria.md](catalogs/soc2-criteria.md) | All 61 Trust Services Criteria (paraphrased), points of focus, typical evidence, library controls, Drata DCF |
| [gdpr-articles.md](catalogs/gdpr-articles.md) | All 99 GDPR articles typed (obligation / scope / authority …); official text for operative articles in the JSON |
| [iso27001-catalog.md](catalogs/iso27001-catalog.md) | Clauses 4–10 and all 93 Annex A controls (titles only), library controls |
| [eu-ai-act-catalog.md](catalogs/eu-ai-act-catalog.md) | Every organisational obligation article with roles and application dates |
| [hipaa-requirements.md](catalogs/hipaa-requirements.md) | 201 HIPAA requirements (full text in JSON), Required/Addressable, library controls |
| [ccpa-requirements.md](catalogs/ccpa-requirements.md) | 42 CCPA statute and regulation sections (full text in JSON) |
| [control-library.md](catalogs/control-library.md) | 166 typical controls with statement, frequency, owner, evidence, and mappings to all six frameworks and Drata DCF |
| [drata-dcf-controls.md](catalogs/drata-dcf-controls.md) | 298 Drata DCF controls (de-branded), library equivalents |
| [drata-tests.md](catalogs/drata-tests.md) | 185 Drata automated tests and the DCF controls they evidence |
| [drata-alignment.md](catalogs/drata-alignment.md) | Where the library deliberately differs from Drata's mappings, and why |
| [policies/README.md](policies/README.md) | 36 de-branded policy templates with control and framework mappings |

| [templates/](templates/) | DPA, privacy notice, HIPAA set (NPP, BAA, authorisation, breach risk assessment, risk analysis), RoPA, DPIA, FRIA, SoA, CCPA risk assessment, audit-response set |
| [updates/README.md](updates/README.md) | Recent rulings, guidance and enforcement with a [verification log](updates/verification-log.md); cite only Verified items without re-checking |
| [deep-dives/](deep-dives/) | Third-party depth per framework (SOC 2, ISO 27001 incl. 2013↔2022 mapping, GDPR, HIPAA, CCPA incl. CCPA-vs-GDPR, EU AI Act, vendor risk incl. SOC 2 report review). Background only; our references win on conflict |
| [references/national/norway.md](references/national/norway.md) | Norwegian layer: personopplysningsloven, Datatilsynet, digitalsikkerhetsloven, KI-loven status, EEA timing |

Helper scripts in the plugin's `scripts/` folder (run with `python3 -I`, using the plugin's install path rather than the user's workspace): `deadlines.py` computes GDPR, HIPAA, California, CCPA and AI Act deadlines from a trigger time; `sample.py` reconciles a population CSV and draws a seeded, period-spread sample. Use them instead of mental date arithmetic or ad-hoc sampling, and show the command used.

Use the control library to propose controls, map one control across frameworks, or build a control matrix. Use the policy templates to draft or benchmark policies; a template is never evidence that the organization has an approved policy.

## Answer a guidance question

1. Identify the question, the framework and edition, the system or processing in scope, and the decision the user actually needs to make. If the framework is not named, infer it from the wording (e.g. "Annex A" → ISO 27001, "CC6" → SOC 2, "DPIA" → GDPR, "BAA" → HIPAA, "Annex III" → EU AI Act, "opt-out of sale" → CCPA) and say which one you assumed.
2. Check applicability before obligations. The privacy and AI laws apply by role and threshold (controller/processor, covered entity/business associate, provider/deployer, CCPA "business"/service provider). SOC 2 and ISO 27001 apply by choice and scope. State the applicability basis, or state that it is unconfirmed.
3. Read the organization's own material (see organization context; check connected knowledge bases and GRC platforms first) before answering in the abstract. Cite the source filename, page/section or record ID for every organization-specific claim.
4. Answer in four separated parts: what the framework requires (cite article/clause/criterion), what the organization has documented, what evidence shows, and what you recommend. Keep recommendation, documented intent, implemented control and verified operation visibly distinct.
5. Check dates and the national layer. For Norwegian organizations or processing read references/national/norway.md. Each framework reference carries a "status as of" date. If the question depends on something listed there as pending, proposed or phased in, verify against the primary source with web search before answering, and say what you checked.
6. Close with concrete next actions and material uncertainties. Label hypothetical examples as hypothetical. A guidance answer is not an audit opinion, a certification decision or legal advice; say so once when the question is about legal applicability or liability, then answer it as fully as the facts allow.

## Route related requests

Read only the sub-skill(s) that apply. For combined requests, run them in sequence and return one coherent answer; never make the user pick skills manually.

| Request | Sub-skill |
| --- | --- |
| Create evidence, notes/photo → activity review, evidence package, evidence request | `../compliance-draft-evidence/SKILL.md` |
| Judge an uploaded artifact, "is this enough for the auditor?" | `../compliance-evaluate-evidence/SKILL.md` |
| Portfolio readiness, gap analysis, remediation plan, auditor request list, Statement of Applicability review | `../compliance-readiness-gaps/SKILL.md` |
| Add/refresh/reconcile policies, GRC exports, catalogs, system descriptions | `../compliance-maintain-sources/SKILL.md` |
| ISMS risk assessment, DPIA, HIPAA security risk analysis, CCPA risk assessment, AI risk/FRIA | `../compliance-risk-assessment/SKILL.md` |
| Vendor/subprocessor review, DPA/BAA/SCC check, reviewing a vendor's SOC 2 or ISO certificate | `../compliance-vendor-review/SKILL.md` |
| Security incident, suspected breach, notification decision and deadlines | `../compliance-incident-breach/SKILL.md` |
| Partial compliance to communicate: management responses, compensating controls, risk acceptance, questionnaire answers, toning down evidence wording | `../compliance-position-gaps/SKILL.md` |

Sub-skills reference shared files as `../infosec-compliance/...`. Resolve paths relative to the file that contains them.
