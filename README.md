# InfoSec Compliance

Company-neutral information security and privacy compliance plugin covering **SOC 2, ISO/IEC 27001, GDPR, HIPAA, the EU AI Act and CCPA/CPRA**, with full requirement catalogs, a mapped control library, Drata's control and test catalogs, and 36 policy templates. Contains no company data.

## Skills

| Skill | Use it for |
| --- | --- |
| `infosec-compliance` (Compliance Guidance) | Requirements, interpretation, control design, cross-framework mapping. Holds the shared rules, catalogs and policy templates; routes to the others |
| `compliance-draft-evidence` | Notes/photos/records → evidence records, activity reviews, evidence requests |
| `compliance-evaluate-evidence` | Judging uploaded evidence against requirements and controls |
| `compliance-readiness-gaps` | Gap analysis, SoA review, remediation register, auditor request list |
| `compliance-maintain-sources` | Ingesting and reconciling policies, GRC exports, catalogs |
| `compliance-risk-assessment` | ISMS risk assessment, DPIA, HIPAA SRA, CCPA risk assessment, AI Act risk management/FRIA |
| `compliance-vendor-review` | Vendor SOC 2/ISO review, DPA/SCC/BAA/CCPA terms, AI vendor duties |
| `compliance-incident-breach` | Breach classification, notification matrix and deadlines, incident record |
| `compliance-position-gaps` | Strongest accurate framing of partial compliance: management responses, compensating controls, risk acceptance, questionnaire answers, toning down wording without misleading |

## Knowledge (skills/infosec-compliance/catalogs)

- SOC 2: all 61 criteria (paraphrased), points of focus, typical evidence
- GDPR: all 99 articles typed; official text for operative articles
- ISO/IEC 27001:2022: clauses 4–10 and all 93 Annex A controls (titles only; licensed text not included)
- EU AI Act: every organisational obligation with roles and dates (as amended by Regulation (EU) 2026/1744)
- HIPAA: 201 requirements with regulation text; CCPA: 42 statute/regulation sections with text
- Control library: 166 controls mapped to all six frameworks and Drata DCF
- Drata: 298 DCF controls, 185 automated tests, alignment notes
- Policies: 36 de-branded templates (skills/infosec-compliance/policies)
- Templates: DPA, privacy notice, HIPAA set (NPP, BAA, authorisation, breach risk assessment, risk analysis), RoPA, DPIA, FRIA, SoA, CCPA risk assessment, audit-response set
- Regulatory updates with a verification log (rulings, EDPB guidance, GDPR and CCPA enforcement to Dec 2026)
- Deep dives per framework (third-party, MIT), incl. ISO 27001 2013↔2022 mapping, SOC 2 report review, CCPA vs GDPR
- Norway layer: personopplysningsloven, Datatilsynet, digitalsikkerhetsloven, KI-loven/EEA status

## Scripts

- `scripts/deadlines.py`: GDPR, HIPAA, California, CCPA and EU AI Act deadlines from a trigger time (`--list` for events)
- `scripts/sample.py`: population reconciliation and seeded, period-spread sampling for control tests

## Organization data

Organization facts come from an installed company-knowledge skill ("company brain"), a connected knowledge base (Notion, Confluence, SharePoint or similar), a connected GRC platform (Drata, Vanta, Secureframe, OneTrust and similar), connected document stores or uploads. The plugin checks what is connected first and reads from it read-only; it never assumes a connector exists. See `skills/infosec-compliance/references/organization-context.md`, `shared-workflow.md` (step 0) and `grc-platform-playbook.md`.

## Tests

`python3 -I tests/run_tests.py` (no dependencies). Current result and method: `tests/TEST_REPORT.md`. Run it after any catalog or skill edit.

Behavioural evals (50 prompts, with/without-skill protocol and grader): `tests/evals/README.md`.

Third-party material and licences: `THIRD_PARTY_NOTICES.md`.

## Keeping it current

Each framework reference and catalog has a "status as of" date (2026-12-07). Re-check: SOC 2 2027 TSC exposure draft (comments to 15 Jan 2027); GDPR Digital Omnibus (proposal) and Procedural Regulation (2 Apr 2027); HIPAA Security Rule NPRM (final action targeted July 2027); EU AI Act Annex III (2 Dec 2027), harmonised standards, EEA/Norway incorporation; CCPA ADMT (1 Jan 2027), 2027 threshold adjustment, April 2028 submissions; the Drata CCPA catalog may not include the 2026 regulation articles.
