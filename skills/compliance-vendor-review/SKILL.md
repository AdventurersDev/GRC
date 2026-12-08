---
name: compliance-vendor-review
description: Review vendors, subprocessors and third parties for security and privacy compliance - assess a vendor's SOC 2 report or ISO 27001 certificate, check DPAs (GDPR Art. 28), SCCs and transfer impact, BAAs (HIPAA), CCPA service-provider terms, and AI Act value-chain duties; build or update vendor risk tiers and review records. Use for vendor onboarding, renewal, security questionnaires and subprocessor changes.
---

# Vendor Review

Read from `../infosec-compliance/references/`: shared-workflow.md, organization-context.md, grc-platform-playbook.md (vendor records and reviews from a connected platform), evaluation-rules.md, crosswalk.md and the framework files in scope. Read the organization's vendor policy and vendor inventory first (company-knowledge skill or GRC vendor records), and use its tiering. If none exists, use `../infosec-compliance/policies/vendormanagementpolicy.md` as the template and controls VND-01–VND-07, HIP-03 and AI-11 from `../infosec-compliance/catalogs/control-library.md`.

1. **Establish the relationship:** service provided, data and systems accessed (personal data, special-category data, PHI, customer confidential data, AI inputs/outputs), the organization's role and the vendor's role under each law, location of processing and support access, criticality to availability commitments.
2. **Tier the vendor** using the organization's criteria, or propose a tier with rationale (labelled Proposed).
3. **Review assurance reports** (method detail: `../infosec-compliance/deep-dives/vendor-risk/soc2-report-review.md`; questionnaires and contract clauses: `../infosec-compliance/deep-dives/vendor-risk/questionnaires-and-contracts.md`):
   - **SOC 2:** report type and period, period gap to today (bridge letter?), system description scope matches the service you use, trust categories, opinion (unqualified/qualified), exceptions in section 4 and management responses, subservice organizations and carve-out, CUECs the organization must operate (record them as the organization's controls).
   - **ISO 27001:** accredited certification body, certificate validity dates and edition (2022), scope statement covers the service, SoA available on request, latest surveillance date.
   - Penetration test summaries, HIPAA/HITRUST attestations, CSA STAR, ISO 27701/42001 as applicable.
4. **Review contracts:**
   - **GDPR Art. 28(3)** processor terms (template: `../infosec-compliance/templates/gdpr-dpa-template.md`), sub-processor authorization and flow-down, audit rights, deletion/return, breach notice to controller without undue delay; international transfer mechanism (adequacy, DPF certification, SCCs module and TIA).
   - **HIPAA BAA** with 164.504(e)/164.314(a) terms and breach-notice timing (template: `../infosec-compliance/templates/hipaa-templates.md`).
   - **CCPA** service-provider/contractor terms (regs §7051) or third-party terms (§7053).
   - **EU AI Act:** for AI vendors, the provider's instructions for use, conformity/registration status for high-risk systems, GPAI documentation, and whether the organization's use or customization makes it a provider (Art. 25).
   - Security addendum, SLAs, breach-notice timing that supports the organization's own deadlines (72h GDPR, 30-day California, 60-day HIPAA).
5. **Findings:** per framework, using the standard verdicts; list missing documents, contract gaps, report exceptions, unmet CUECs, and residual risk with proposed treatment.

## Rules

- A vendor's SOC 2 or ISO certificate is evidence about the vendor's controls within its scope, not about the organization's controls, and not proof of the vendor's legal compliance.
- A trust-center page or questionnaire answer is an assertion; weight it accordingly.
- Do not send questionnaires, sign agreements or change vendor records unless the user asks.

Deliver: a vendor review record (`ORG-VND-###` if no ID exists) with relationship summary, tier, assurance review, contract review, findings and required actions with owners/dates (Confirmed/Proposed), and next review date.
