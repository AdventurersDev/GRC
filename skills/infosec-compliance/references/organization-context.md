# Organization context

This plugin is framework knowledge plus a working method. It holds no company data. Facts about the organization come from outside it, in this order:

1. **Organization context skill or knowledge base.** If a company-knowledge skill is installed, or a knowledge center or knowledge base is connected (a "company brain", a Notion or Confluence workspace, a SharePoint library), read it first and treat its sources as the organization's record. Follow its own source-handling rules for citations, versions and access. Start from its index or home page; do not crawl the whole space.
2. **Connected GRC platform.** If a GRC connector is available (for example Drata; Vanta, Secureframe, OneTrust and similar work the same way), use it read-only, following the [GRC platform playbook](grc-platform-playbook.md), for controls, requirements, monitors/tests, evidence, policies, personnel, vendors and risks. Do not change statuses, upload evidence, create tickets or exclude resources unless the user asks for that specific write. See [GRC sources](grc-sources.md).
3. **Connected document stores** (SharePoint, Google Drive, Notion, Confluence) for policies and operational records, read-only, targeted to the compliance folder the user names.
4. **Files the user uploads in the conversation.**
5. **Ask.** Only for facts that are material and not found above.

## Context register

Keep a working register for the engagement and show it when scope matters. One row per fact:

| Field | Meaning |
| --- | --- |
| Fact | e.g. legal entity, system boundary, audit period, selected TSC categories, ISO scope statement, GDPR role, HIPAA role, AI Act role, CCPA business status |
| Value | as stated |
| Status | Confirmed / Assertion / Proposed / Unknown |
| Source | file + page/section, record ID, connector record, or "user, <date>" |
| Effective date, supersedes | when known |

Confirmed requires a documented, authoritative source (approved document, signed agreement, auditor communication) or explicit owner confirmation. A statement in chat is an Assertion until corroborated. Preserve conflicting sources side by side and flag them for the accountable owner; never resolve an approval or ownership conflict silently.

## Minimum scope facts by framework

- **SOC 2:** service organization and system, Type I or II, period and timezone, Trust Services categories selected, subservice organizations and inclusive/carve-out treatment, complementary user-entity controls (CUECs), auditor.
- **ISO/IEC 27001:** ISMS scope statement (clause 4.3), interested parties and requirements, Statement of Applicability version, certification body and audit stage, edition (2022 + Amd 1:2024).
- **GDPR:** controller / processor / joint-controller role per processing activity, establishment in the EU or Art. 3(2) targeting/monitoring, lead supervisory authority, records of processing (Art. 30), international transfers.
- **HIPAA:** covered entity, business associate or subcontractor; which ePHI flows exist; BAAs in place.
- **EU AI Act:** each AI system or GPAI model in use or offered; role (provider, deployer, importer, distributor, authorized representative); risk classification; EU nexus.
- **CCPA/CPRA:** whether the organization meets the "business" definition; role as service provider/contractor/third party; whether it sells/shares personal information or uses sensitive PI; whether ADMT, risk-assessment or cybersecurity-audit triggers apply.

## Onboarding a new organization

Start with whatever exists. Ask first for: the control register or GRC export, approved policies, and the scope/period for the target framework. Then request operational evidence for the controls in question. A system description, data-flow diagram, risk register, RoPA and previous auditor request list are high-value if they exist. Do not require a complete upload batch before starting.

## Identifiers

Preserve the organization's existing IDs (control codes, GRC numeric IDs, policy numbers). Where none exist, assign provisional IDs with the organization's short prefix if known, otherwise `ORG-`: `ORG-CTRL-###`, `ORG-EV-###`, `ORG-TEST-###`, `ORG-GAP-###`, `ORG-RISK-###`, `ORG-VND-###`, `ORG-INC-###`. Mark them provisional.
