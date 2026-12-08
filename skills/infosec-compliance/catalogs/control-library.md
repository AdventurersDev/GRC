<!-- Rendered from the JSON file of the same name next to this file. Keep both in sync; tests/run_tests.py checks that they agree. -->
# Common control library
166 typical controls mapped to SOC 2 criteria, GDPR articles, ISO/IEC 27001:2022 clauses and Annex A controls, EU AI Act articles, and equivalent Drata DCF controls (which in turn link to the HIPAA and CCPA catalogs). Mappings are **Related/Partial** starting points (see references/crosswalk.md): confirm against the organization's actual control before testing.

## Governance

### GOV-01 — Information security and privacy policy set

Management approves a set of information security and data protection policies, publishes them to personnel, and reviews and re-approves them at least annually.

Frequency: Annual · Owner: Security Officer · Type: Preventive

SOC 2: CC1.1, CC2.1, CC2.2, CC5.2, CC5.3 · GDPR: Art. 5, Art. 24, Art. 32, Art. 25 · ISO 27001: A.5.1, A.5.10, 4.4, 5.2 · EU AI Act: — · Drata DCF: DCF-13, DCF-32, DCF-33, DCF-37

Evidence: Approved policy set with version history and approval record; Publication location and acknowledgment records; Annual review record

### GOV-02 — Code of conduct

Personnel acknowledge the code of conduct at hire and annually; it sets ethical standards, conflicts of interest and reporting expectations.

Frequency: At hire; annual · Owner: HR · Type: Preventive

SOC 2: CC1.1, CC1.4, CC1.5 · GDPR: — · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-44

Evidence: Code of conduct; Signed acknowledgments for sampled personnel

### GOV-03 — Governing body oversight

A board or equivalent governing body with a documented charter, independent of management where required, meets at least annually to oversee security, privacy and risk, including significant findings.

Frequency: Annual or quarterly · Owner: CEO / Board · Type: Detective

SOC 2: CC1.2, CC1.3, CC4.2 · GDPR: Art. 24 · ISO 27001: 5.1 · EU AI Act: — · Drata DCF: DCF-41, DCF-144, DCF-146, DCF-143

Evidence: Board charter; Minutes with security/risk agenda items; Board composition

### GOV-04 — Organizational structure, roles and responsibilities

An org chart and documented roles define reporting lines and security/privacy responsibilities, including a named security officer and privacy lead; reviewed annually.

Frequency: Annual · Owner: CEO · Type: Preventive

SOC 2: CC1.2, CC1.3, CC1.5, CC2.2, CC5.3 · GDPR: Art. 24 · ISO 27001: A.5.2, A.5.4, 5.3 · EU AI Act: — · Drata DCF: DCF-14, DCF-42, DCF-34, DCF-190, DCF-179

Evidence: Org chart; Role descriptions incl. security and privacy roles; Appointment of security officer

### GOV-05 — Compliance obligations and objectives register

Legal, regulatory and contractual requirements and the related security, availability, confidentiality and privacy objectives are identified, owned and reviewed annually.

Frequency: Annual · Owner: Compliance Officer · Type: Preventive

SOC 2: CC2.1, CC3.1 · GDPR: Art. 5, Art. 24 · ISO 27001: A.5.31 · EU AI Act: — · Drata DCF: —

Evidence: Obligations register; Documented objectives

### GOV-06 — Policy exception management

Exceptions to policies are requested, risk-assessed, approved by an authorised owner, time-limited and tracked.

Frequency: Event-driven · Owner: Security Officer · Type: Preventive

SOC 2: CC5.3, CC3.2 · GDPR: Art. 24 · ISO 27001: — · EU AI Act: — · Drata DCF: —

Evidence: Exception register with approvals and expiry dates

### GOV-07 — Control monitoring and internal evaluation

Controls are monitored continuously where automated and evaluated periodically (internal audit or control self-assessment) by objective personnel; results are recorded.

Frequency: Continuous; annual internal evaluation · Owner: Compliance Officer · Type: Detective

SOC 2: CC4.1, CC3.3 · GDPR: Art. 24, Art. 32 · ISO 27001: A.5.36, 9.1 · EU AI Act: — · Drata DCF: DCF-160

Evidence: Continuous monitoring run history; Internal audit/self-assessment reports

### GOV-08 — Deficiency and finding management

Control deficiencies, audit findings and test failures are logged, risk-rated, assigned, communicated to management (and the board when significant) and tracked to closure.

Frequency: Continuous · Owner: Compliance Officer · Type: Corrective

SOC 2: CC4.2 · GDPR: Art. 24 · ISO 27001: 10.1, 10.2 · EU AI Act: — · Drata DCF: —

Evidence: Finding tracker with owners and dates; Management/board reporting

### GOV-09 — Privacy program scope and accountability

The privacy program documents its scope, the organization's controller/processor role per processing activity, applicable jurisdictions and accountable owners, and is reviewed annually.

Frequency: Annual · Owner: Privacy Lead / DPO · Type: Preventive

SOC 2: CC1.3, P8.1 · GDPR: Art. 5, Art. 24, Art. 35, Art. 30 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-526, DCF-535, DCF-545

Evidence: Privacy program charter/scope; Role determination per processing activity; Annual review record

### GOV-10 — Contact with authorities and special interest groups

Contacts with relevant authorities (e.g. data protection authority, CERT, law enforcement) and security interest groups are defined and maintained.

Frequency: Annual review · Owner: Security Officer · Type: Preventive

SOC 2: CC2.3 · GDPR: Art. 31 · ISO 27001: A.5.5, A.5.6 · EU AI Act: — · Drata DCF: —

Evidence: Contact list; Memberships/subscriptions

### GOV-11 — Intellectual property and records protection

Licences and IP rights are respected; records are protected from loss, falsification and unauthorised access per retention rules.

Frequency: Continuous · Owner: Legal · Type: Preventive

SOC 2: CC2.3, C1.1 · GDPR: Art. 5, Art. 32 · ISO 27001: A.5.32, A.5.33 · EU AI Act: — · Drata DCF: —

Evidence: Licence inventory; Records retention and protection rules

## ISMS (ISO 27001)

### ISMS-01 — ISMS context and scope

Internal and external issues (including whether climate change is relevant), interested parties and their requirements, and the ISMS scope with interfaces and dependencies are documented and reviewed at least annually.

Frequency: Annual · Owner: Security Officer · Type: Preventive

SOC 2: — · GDPR: — · ISO 27001: 4.1, 4.2, 4.3, 4.4 · EU AI Act: — · Drata DCF: —

Evidence: Context/issues register; Interested-party register; Scope statement

### ISMS-02 — Statement of Applicability

A versioned, approved Statement of Applicability lists necessary controls, justification for inclusion, implementation status and justification for any Annex A exclusion, consistent with the risk treatment plan.

Frequency: Annual; on change · Owner: Security Officer · Type: Preventive

SOC 2: — · GDPR: — · ISO 27001: 6.1.3 · EU AI Act: — · Drata DCF: —

Evidence: Approved SoA with version history; Reconciliation to risk treatment plan

### ISMS-03 — Security objectives and performance measurement

Measurable information security objectives are set, with metrics, owners and plans; performance is monitored and evaluated against them.

Frequency: Quarterly / annual · Owner: Security Officer · Type: Detective

SOC 2: CC3.1, CC4.1 · GDPR: — · ISO 27001: 6.2, 8.1, 9.1 · EU AI Act: — · Drata DCF: —

Evidence: Objectives with metrics; Measurement results

### ISMS-04 — Management review

Top management reviews the ISMS at planned intervals covering status of actions, changes in issues, performance, feedback, risk results and improvement opportunities, recording decisions.

Frequency: Annual · Owner: CEO · Type: Detective

SOC 2: CC1.2, CC4.2 · GDPR: Art. 24 · ISO 27001: 5.1, 7.1, 9.3, 10.1 · EU AI Act: — · Drata DCF: —

Evidence: Management review minutes covering required inputs and outputs

### ISMS-05 — Control of documented information

Documents and records required by the ISMS are identified, versioned, approved, distributed, protected and retained per defined rules.

Frequency: Continuous · Owner: Compliance Officer · Type: Preventive

SOC 2: CC2.1, CC5.3 · GDPR: Art. 5, Art. 24 · ISO 27001: 7.5 · EU AI Act: — · Drata DCF: —

Evidence: Document control procedure; Document register

### ISMS-06 — Internal audit programme

An internal audit programme covers the ISMS and Annex A controls at planned intervals, uses objective auditors, and reports results to management.

Frequency: Annual · Owner: Compliance Officer · Type: Detective

SOC 2: CC4.1 · GDPR: Art. 24, Art. 39 · ISO 27001: A.5.35, 9.2 · EU AI Act: — · Drata DCF: —

Evidence: Audit programme; Audit reports; Auditor independence

## People

### HR-01 — Background screening

Background checks proportionate to role and permitted by local law are completed before or at hire for employees and contractors with system access.

Frequency: At hire · Owner: HR · Type: Preventive

SOC 2: CC1.1, CC1.4 · GDPR: — · ISO 27001: A.6.1 · EU AI Act: — · Drata DCF: DCF-39, DCF-46, DCF-40

Evidence: Screening procedure; Completion records for sampled hires

### HR-02 — Employment and contractor terms

Employment contracts and contractor agreements include confidentiality, acceptable use, security and data protection responsibilities.

Frequency: At hire · Owner: HR · Type: Preventive

SOC 2: CC1.1, CC1.3, CC1.4, C1.1 · GDPR: Art. 28, Art. 29, Art. 32 · ISO 27001: A.6.2, A.6.6 · EU AI Act: — · Drata DCF: DCF-173, DCF-40

Evidence: Signed agreements with confidentiality clauses

### HR-03 — Security awareness training

Personnel complete security awareness training at onboarding and at least annually, including phishing, incident reporting and policy obligations.

Frequency: At hire; annual · Owner: Security Officer · Type: Preventive

SOC 2: CC1.4, CC2.2 · GDPR: Art. 32, Art. 39 · ISO 27001: A.5.4, A.6.3, 7.2, 7.3 · EU AI Act: — · Drata DCF: DCF-36

Evidence: Training content; Completion reports with dates

### HR-04 — Data protection training

Personnel who handle personal data complete data protection training covering principles, rights requests, breach reporting and role-specific duties, at onboarding and annually.

Frequency: At hire; annual · Owner: Privacy Lead / DPO · Type: Preventive

SOC 2: CC1.4, CC2.2 · GDPR: Art. 5, Art. 24, Art. 32, Art. 39 · ISO 27001: A.6.3 · EU AI Act: — · Drata DCF: DCF-196

Evidence: Privacy training content; Completion records

### HR-05 — Performance evaluations

Managers evaluate personnel at least annually, including adherence to security and conduct responsibilities.

Frequency: Annual · Owner: HR · Type: Detective

SOC 2: CC1.1, CC1.4, CC1.5 · GDPR: — · ISO 27001: 7.2 · EU AI Act: — · Drata DCF: DCF-38

Evidence: Evaluation records for sampled personnel

### HR-06 — Disciplinary process

A documented disciplinary process addresses violations of security, privacy and conduct policies.

Frequency: Event-driven · Owner: HR · Type: Corrective

SOC 2: CC1.5 · GDPR: Art. 32 · ISO 27001: A.6.4 · EU AI Act: — · Drata DCF: DCF-570

Evidence: Disciplinary policy; Case records where applicable

### HR-07 — Offboarding

On termination, a checklist revokes logical and physical access within a defined time (e.g. one business day), recovers assets and reminds of continuing confidentiality.

Frequency: Event-driven · Owner: HR / IT · Type: Preventive

SOC 2: CC6.2, CC6.3, CC6.4, CC6.5, C1.2 · GDPR: Art. 32 · ISO 27001: A.5.11, A.6.5 · EU AI Act: — · Drata DCF: DCF-43, DCF-70

Evidence: Offboarding checklist records; HR terminations reconciled to access removal timestamps

### HR-08 — Remote working

Remote working is permitted under rules covering device security, network use, physical environment and data handling.

Frequency: Continuous · Owner: IT · Type: Preventive

SOC 2: CC6.1, CC6.6 · GDPR: Art. 32 · ISO 27001: A.6.7 · EU AI Act: — · Drata DCF: —

Evidence: Remote working policy; Device compliance evidence

## Risk

### RSK-01 — Risk assessment

A documented methodology drives a risk assessment at least annually and on significant change, covering threats, vulnerabilities, fraud, vendors, business disruption and impact on commitments.

Frequency: Annual; on change · Owner: Security Officer · Type: Detective

SOC 2: CC3.1, CC3.2, CC3.3, CC3.4, CC5.1, CC5.2, CC5.3, CC9.1, A1.2, CC4.1, CC4.2 · GDPR: Art. 24, Art. 25, Art. 32 · ISO 27001: 6.1.1, 6.1.2, 8.2 · EU AI Act: — · Drata DCF: DCF-15, DCF-16

Evidence: Risk methodology/policy; Dated risk assessment report and register

### RSK-02 — Risk treatment plan

Each assessed risk has a treatment decision, owner and due date; residual risk acceptance is approved by an authorised owner.

Frequency: Annual; on change · Owner: Security Officer · Type: Corrective

SOC 2: CC3.1, CC3.2, CC3.3, CC3.4, CC4.2, CC5.1, CC5.2, CC9.1 · GDPR: Art. 24, Art. 32 · ISO 27001: 6.1.3, 8.3 · EU AI Act: — · Drata DCF: DCF-17

Evidence: Risk treatment plan; Risk acceptance approvals

### RSK-03 — Fraud risk assessment

Fraud risks (incentives, opportunities, misuse of access, data manipulation) are assessed as part of or alongside the risk assessment.

Frequency: Annual · Owner: Security Officer / Finance · Type: Detective

SOC 2: CC3.3 · GDPR: — · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-778

Evidence: Fraud risk assessment

### RSK-04 — Significant change assessment

Significant changes to the business, technology, vendors, leadership or regulation trigger a documented reassessment of risks and controls.

Frequency: Event-driven · Owner: Security Officer · Type: Detective

SOC 2: CC3.4 · GDPR: Art. 24, Art. 35 · ISO 27001: A.5.8, 6.3 · EU AI Act: — · Drata DCF: —

Evidence: Change impact assessments; Management minutes

### RSK-05 — Threat intelligence

Threat and vulnerability information from external sources is collected and used in risk assessment and vulnerability management.

Frequency: Continuous · Owner: Security Officer · Type: Detective

SOC 2: CC3.2, CC7.1 · GDPR: Art. 32 · ISO 27001: A.5.7 · EU AI Act: — · Drata DCF: —

Evidence: Threat feed subscriptions; Advisories acted on

### RSK-06 — Cyber insurance

Cyber liability insurance is maintained and reviewed against the risk profile.

Frequency: Annual · Owner: CFO · Type: Corrective

SOC 2: CC9.1 · GDPR: — · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-157

Evidence: Insurance policy and renewal

## Communication

### COM-01 — Customer commitments and system description

Service commitments, system requirements and responsibilities are communicated to customers through terms of service, MSAs, SLAs and published security documentation.

Frequency: On change · Owner: Legal / Product · Type: Preventive

SOC 2: CC2.3, CC3.1 · GDPR: — · ISO 27001: 7.4 · EU AI Act: — · Drata DCF: DCF-63, DCF-64

Evidence: Terms of service/MSA/SLA; Security documentation or trust page; System description

### COM-02 — External reporting channel

Customers and third parties have a published channel to report security issues, vulnerabilities, incidents and complaints (e.g. security contact, responsible disclosure policy).

Frequency: Continuous · Owner: Security Officer · Type: Detective

SOC 2: CC2.3, CC7.3, P8.1 · GDPR: — · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-8

Evidence: Published contact/disclosure policy; Reports received and handled

### COM-03 — Internal communication and whistleblowing channels

Internal channels communicate security responsibilities and let personnel report concerns, incidents and ethics issues, including anonymously.

Frequency: Continuous · Owner: HR / Security Officer · Type: Detective

SOC 2: CC1.1, CC1.5, CC2.2 · GDPR: — · ISO 27001: A.6.8, 7.4 · EU AI Act: — · Drata DCF: DCF-9, DCF-35

Evidence: Internal channel description; Whistleblowing policy; Announcements

### COM-04 — Customer change notifications

Customers are notified of significant changes affecting commitments, security or system boundaries.

Frequency: Event-driven · Owner: Product · Type: Preventive

SOC 2: CC2.3 · GDPR: — · ISO 27001: — · EU AI Act: — · Drata DCF: —

Evidence: Release notes/change notices

### COM-05 — Architecture, network and data-flow diagrams

Current architecture, network and data-flow diagrams for in-scope systems are maintained and reviewed at least annually.

Frequency: Annual · Owner: Engineering Lead · Type: Preventive

SOC 2: CC2.1 · GDPR: Art. 30, Art. 32 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-21, DCF-22

Evidence: Dated diagrams with review record

## Assets & endpoints

### AST-01 — Asset inventory

Hardware, software and cloud assets in scope are inventoried with owners and kept current (automated where possible).

Frequency: Continuous; quarterly review · Owner: IT · Type: Preventive

SOC 2: CC2.1, CC6.1 · GDPR: Art. 32 · ISO 27001: A.5.9 · EU AI Act: — · Drata DCF: DCF-20, DCF-182

Evidence: Asset inventory export; Cloud resource inventory

### AST-02 — Data classification

Information is classified by sensitivity (e.g. public, internal, confidential, restricted/personal) with handling rules for each level.

Frequency: Annual review · Owner: Security Officer · Type: Preventive

SOC 2: CC2.1, CC6.1, C1.1, CC6.7 · GDPR: Art. 5, Art. 9, Art. 32 · ISO 27001: A.5.12 · EU AI Act: — · Drata DCF: DCF-45, DCF-1

Evidence: Data classification policy; Classified data inventory

### AST-03 — Secure disposal of media and devices

Devices and media are sanitised or destroyed using approved methods before disposal or reuse; paper with sensitive data is shredded; disposal is recorded.

Frequency: Event-driven · Owner: IT · Type: Preventive

SOC 2: CC6.5, C1.2, P4.3 · GDPR: Art. 5, Art. 32 · ISO 27001: A.7.10, A.7.14 · EU AI Act: — · Drata DCF: DCF-107, DCF-109, DCF-123

Evidence: Disposal procedure; Wipe/destruction certificates

### AST-04 — Mobile device management

Company endpoints are enrolled in MDM enforcing encryption, screen lock, OS updates and remote wipe.

Frequency: Continuous · Owner: IT · Type: Preventive

SOC 2: CC6.1, CC6.4, CC6.5, CC6.7, CC6.8 · GDPR: Art. 32 · ISO 27001: A.5.10, A.7.9, A.7.10, A.8.1 · EU AI Act: — · Drata DCF: DCF-574

Evidence: MDM enrolment and compliance report

### END-01 — Endpoint disk encryption

Full-disk encryption is enforced on laptops and workstations.

Frequency: Continuous · Owner: IT · Type: Preventive

SOC 2: CC6.1, CC6.7 · GDPR: Art. 32, Art. 34 · ISO 27001: A.8.1 · EU AI Act: — · Drata DCF: DCF-52

Evidence: MDM encryption compliance report

### END-02 — Anti-malware / EDR

Anti-malware or EDR is deployed on endpoints and servers where applicable, updates automatically and alerts are reviewed.

Frequency: Continuous · Owner: IT · Type: Detective

SOC 2: CC6.8, CC7.1, CC7.2 · GDPR: Art. 32 · ISO 27001: A.8.7 · EU AI Act: — · Drata DCF: DCF-50, DCF-293, DCF-294

Evidence: EDR coverage report; Alert handling records

### END-03 — Automatic security updates

Operating system and application security updates are applied automatically or within defined timelines on endpoints and servers.

Frequency: Continuous · Owner: IT · Type: Preventive

SOC 2: CC6.7, CC6.8, CC7.1 · GDPR: Art. 32 · ISO 27001: A.8.1 · EU AI Act: — · Drata DCF: DCF-51, DCF-152, DCF-191

Evidence: Patch compliance report

### END-04 — Screen lock

Endpoints lock automatically after a short period of inactivity.

Frequency: Continuous · Owner: IT · Type: Preventive

SOC 2: CC6.1, CC6.6 · GDPR: Art. 32 · ISO 27001: A.7.7 · EU AI Act: — · Drata DCF: DCF-48

Evidence: MDM screen-lock setting

### END-05 — Password manager

Personnel use an approved password manager for credentials.

Frequency: Continuous · Owner: IT · Type: Preventive

SOC 2: CC6.1 · GDPR: Art. 32 · ISO 27001: A.5.17 · EU AI Act: — · Drata DCF: DCF-49

Evidence: Password manager deployment records

### AST-05 — Labelling and information transfer

Information is labelled per classification where practical, and transfer of information (email, file sharing, physical) follows rules and agreements protecting it.

Frequency: Continuous · Owner: Security Officer · Type: Preventive

SOC 2: CC6.7, C1.1 · GDPR: Art. 32 · ISO 27001: A.5.13, A.5.14 · EU AI Act: — · Drata DCF: —

Evidence: Labelling guidance; Transfer rules; Transfer agreements

## Access control

### ACC-01 — Access control policy

An access control policy defines least privilege, need to know, provisioning, review, removal and authentication requirements.

Frequency: Annual review · Owner: Security Officer · Type: Preventive

SOC 2: CC5.2, CC5.3, CC6.1, CC6.2, CC6.3 · GDPR: Art. 25, Art. 29, Art. 32 · ISO 27001: A.5.15 · EU AI Act: — · Drata DCF: DCF-10

Evidence: Approved access control policy

### ACC-02 — Unique user IDs

Every user has a unique identity; shared and generic accounts are prohibited or tightly controlled.

Frequency: Continuous · Owner: IT · Type: Preventive

SOC 2: CC6.1, CC6.2, CC6.3 · GDPR: Art. 32 · ISO 27001: A.5.16 · EU AI Act: — · Drata DCF: DCF-71

Evidence: User listings showing unique accounts; Exception list for service accounts

### ACC-03 — Multi-factor authentication

MFA is enforced for workforce access to the identity provider, production, cloud consoles, code repositories and remote access.

Frequency: Continuous · Owner: IT · Type: Preventive

SOC 2: CC6.1, CC6.6 · GDPR: Art. 32 · ISO 27001: A.8.5 · EU AI Act: — · Drata DCF: DCF-67

Evidence: IdP MFA enforcement settings; MFA coverage report

### ACC-04 — Authentication standards and session management

SSO, password standards, lockout after failed attempts and application session timeouts are enforced.

Frequency: Continuous · Owner: IT · Type: Preventive

SOC 2: CC6.1, CC6.6 · GDPR: Art. 32 · ISO 27001: A.5.17, A.8.5 · EU AI Act: — · Drata DCF: DCF-62, DCF-339, DCF-124, DCF-58, DCF-68

Evidence: IdP password and lockout settings; Session timeout configuration

### ACC-05 — Access provisioning with approval

Access to systems and data is requested, approved by an authorised manager or owner based on least privilege, and recorded before being granted.

Frequency: Event-driven · Owner: IT / System owners · Type: Preventive

SOC 2: CC5.1, CC6.2, CC6.3 · GDPR: Art. 25, Art. 29, Art. 32 · ISO 27001: A.5.16, A.5.18 · EU AI Act: — · Drata DCF: DCF-69

Evidence: Access request tickets with approvals for sampled grants

### ACC-06 — Timely access removal

Access is removed promptly on termination or role change, reconciled against HR records.

Frequency: Event-driven · Owner: IT · Type: Preventive

SOC 2: CC6.2, CC6.3 · GDPR: Art. 32 · ISO 27001: A.5.16, A.5.18 · EU AI Act: — · Drata DCF: DCF-70, DCF-43

Evidence: Termination-to-removal reconciliation

### ACC-07 — Periodic user access reviews

System owners review user and privileged access to in-scope systems at least quarterly; inappropriate access is removed and the review is evidenced.

Frequency: Quarterly · Owner: System owners · Type: Detective

SOC 2: CC4.1, CC6.1, CC6.2, CC6.3, CC6.4 · GDPR: Art. 25, Art. 32 · ISO 27001: A.5.18 · EU AI Act: — · Drata DCF: DCF-11

Evidence: Review records with reviewer, date, population and resulting changes

### ACC-08 — Privileged access management

Administrative access is limited to named individuals, uses separate or elevated accounts with MFA, is logged, and reviewed.

Frequency: Continuous; quarterly review · Owner: Security Officer · Type: Preventive

SOC 2: CC6.1, CC6.3 · GDPR: Art. 32 · ISO 27001: A.8.2 · EU AI Act: — · Drata DCF: —

Evidence: Privileged user list; Admin activity logs; Review records

### ACC-09 — Role-based access and segregation of duties

Access is granted through roles reflecting job function and least privilege; incompatible duties (e.g. develop and deploy unreviewed code) are separated.

Frequency: Continuous · Owner: Security Officer · Type: Preventive

SOC 2: CC5.1, CC6.1, CC6.3, C1.1 · GDPR: Art. 25, Art. 29, Art. 32 · ISO 27001: A.5.3, A.8.3 · EU AI Act: — · Drata DCF: DCF-59, DCF-329

Evidence: Role/permission matrix; SoD design

### ACC-10 — Secrets and service account management

Secrets are stored in a managed vault, rotated, never committed to code; service accounts have owners and minimal rights.

Frequency: Continuous · Owner: Engineering Lead · Type: Preventive

SOC 2: CC6.1 · GDPR: Art. 32 · ISO 27001: A.5.17 · EU AI Act: — · Drata DCF: DCF-60

Evidence: Vault configuration; Secret scanning results; Service account inventory

### ACC-11 — Restricted and logged access to production and customer data

Access to production systems and customer/personal data is restricted to authorised roles, time-bound where possible, and logged for review.

Frequency: Continuous · Owner: Engineering Lead · Type: Preventive

SOC 2: CC6.1, CC6.3, C1.1, CC7.2 · GDPR: Art. 28, Art. 29, Art. 32 · ISO 27001: A.8.3 · EU AI Act: — · Drata DCF: DCF-2

Evidence: Production access list; Access logs; Break-glass records

## Network & cryptography

### NET-01 — Network security controls

Firewalls/security groups enforce default-deny with documented rules; rule sets are reviewed at least annually.

Frequency: Continuous; annual review · Owner: Engineering Lead · Type: Preventive

SOC 2: CC6.1, CC6.6 · GDPR: Art. 32 · ISO 27001: A.8.20 · EU AI Act: — · Drata DCF: —

Evidence: Security-group/firewall configuration; Rule review record

### NET-02 — Network segmentation and environment separation

Production is segmented from development/test and corporate networks.

Frequency: Continuous · Owner: Engineering Lead · Type: Preventive

SOC 2: CC6.1, CC6.6, CC8.1 · GDPR: Art. 32 · ISO 27001: A.8.22, A.8.31 · EU AI Act: — · Drata DCF: —

Evidence: Network diagram; VPC/account separation evidence

### NET-03 — Secure remote access

Remote administrative access uses an approved VPN/zero-trust solution with MFA.

Frequency: Continuous · Owner: IT · Type: Preventive

SOC 2: CC6.1, CC6.6 · GDPR: Art. 32 · ISO 27001: A.8.21 · EU AI Act: — · Drata DCF: —

Evidence: Remote access configuration

### NET-04 — WAF and DDoS protection

Internet-facing applications are protected by a web application firewall and DDoS protection with monitored alerts.

Frequency: Continuous · Owner: Engineering Lead · Type: Preventive

SOC 2: CC6.6, CC7.2 · GDPR: Art. 32 · ISO 27001: A.8.21 · EU AI Act: — · Drata DCF: DCF-88

Evidence: WAF configuration and alert logs

### NET-05 — Intrusion and threat detection

Intrusion detection/prevention or cloud threat detection monitors infrastructure and alerts on suspicious activity.

Frequency: Continuous · Owner: Security Officer · Type: Detective

SOC 2: CC6.8, CC7.1, CC7.2 · GDPR: Art. 32 · ISO 27001: A.8.16 · EU AI Act: — · Drata DCF: DCF-87, DCF-91

Evidence: Threat detection configuration; Alert population and triage

### CRY-01 — Encryption at rest

Databases, storage and backups containing customer or personal data are encrypted at rest with strong algorithms.

Frequency: Continuous · Owner: Engineering Lead · Type: Preventive

SOC 2: CC6.1, CC6.6, C1.1 · GDPR: Art. 32, Art. 34 · ISO 27001: A.8.24 · EU AI Act: — · Drata DCF: DCF-54

Evidence: Storage/database encryption settings

### CRY-02 — Encryption in transit

Data in transit over public networks uses TLS 1.2 or higher; weak protocols and ciphers are disabled.

Frequency: Continuous · Owner: Engineering Lead · Type: Preventive

SOC 2: CC6.1, CC6.6, CC6.7, C1.1 · GDPR: Art. 32 · ISO 27001: A.5.14, A.8.24 · EU AI Act: — · Drata DCF: DCF-55, DCF-3

Evidence: TLS configuration/scan results

### CRY-03 — Cryptographic key management

Encryption keys are generated, stored, rotated and access-restricted in a managed key service per an encryption policy.

Frequency: Continuous; annual review · Owner: Security Officer · Type: Preventive

SOC 2: CC6.1 · GDPR: Art. 32 · ISO 27001: A.8.24 · EU AI Act: — · Drata DCF: DCF-181, DCF-93

Evidence: Encryption policy; KMS configuration and access policy

## Operations & monitoring

### CFG-01 — Hardening and configuration baselines

Systems are configured to documented hardening standards (e.g. CIS) and monitored for drift.

Frequency: Continuous · Owner: Engineering Lead · Type: Preventive

SOC 2: CC6.1, CC7.1, CC8.1 · GDPR: Art. 25, Art. 32 · ISO 27001: A.8.9 · EU AI Act: — · Drata DCF: DCF-12, DCF-151

Evidence: Hardening standards; Configuration monitoring results

### VUL-01 — Vulnerability scanning

Infrastructure, containers and applications are scanned for vulnerabilities at least monthly or continuously; results are triaged.

Frequency: Continuous / monthly · Owner: Security Officer · Type: Detective

SOC 2: CC3.2, CC4.1, CC5.2, CC7.1 · GDPR: Art. 32 · ISO 27001: A.8.8 · EU AI Act: — · Drata DCF: DCF-18

Evidence: Scan reports with dates and scope

### VUL-02 — Penetration testing

An independent penetration test of the production environment is performed at least annually; results are reviewed by management and findings tracked to resolution.

Frequency: Annual · Owner: Security Officer · Type: Detective

SOC 2: CC3.2, CC4.1, CC4.2, CC5.2, CC7.1 · GDPR: Art. 32 · ISO 27001: A.5.35 · EU AI Act: Art. 15 · Drata DCF: DCF-19

Evidence: Pen test report; Remediation tickets and retest

### VUL-03 — Vulnerability remediation SLAs

Vulnerabilities are remediated within severity-based timelines or have approved exceptions.

Frequency: Continuous · Owner: Engineering Lead · Type: Corrective

SOC 2: CC4.2, CC7.1 · GDPR: Art. 32 · ISO 27001: A.8.8 · EU AI Act: — · Drata DCF: —

Evidence: Remediation SLA policy; Ageing report; Exception approvals

### VUL-04 — Code and dependency scanning

Static analysis, dependency and secret scanning run in CI on code changes.

Frequency: Per change · Owner: Engineering Lead · Type: Detective

SOC 2: CC7.1, CC8.1 · GDPR: Art. 25, Art. 32 · ISO 27001: A.8.28, A.8.29 · EU AI Act: — · Drata DCF: —

Evidence: CI scan configuration and results

### LOG-01 — Logging and monitoring policy

A policy defines what is logged, retention, protection and review responsibilities.

Frequency: Annual review · Owner: Security Officer · Type: Preventive

SOC 2: CC7.2 · GDPR: Art. 32 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-741

Evidence: Approved logging and monitoring policy

### LOG-02 — Centralised security logging

Security-relevant events from infrastructure, applications and identity systems are collected centrally, protected from tampering and retained per policy.

Frequency: Continuous · Owner: Engineering Lead · Type: Detective

SOC 2: CC7.2 · GDPR: Art. 32 · ISO 27001: A.8.15 · EU AI Act: — · Drata DCF: DCF-79, DCF-80, DCF-177

Evidence: Log sources list; Retention configuration; Access restrictions on logs

### LOG-03 — Alerting and event triage

Alerts on security-relevant events are routed to responsible staff, triaged and escalated per defined criteria.

Frequency: Continuous · Owner: Security Officer · Type: Detective

SOC 2: CC7.2, CC7.3 · GDPR: Art. 32, Art. 33 · ISO 27001: A.5.25, A.8.16 · EU AI Act: — · Drata DCF: DCF-189

Evidence: Alert rules; Alert population with triage outcomes

### OPS-01 — Documented operating procedures

Operating procedures for information processing facilities are documented and available to those who need them.

Frequency: Annual review · Owner: Engineering Lead · Type: Preventive

SOC 2: CC5.3, CC7.4 · GDPR: — · ISO 27001: A.5.37, 8.1 · EU AI Act: — · Drata DCF: —

Evidence: Runbooks; Review dates

### OPS-02 — Clock synchronisation

System clocks are synchronised to approved time sources so logs can be correlated.

Frequency: Continuous · Owner: Engineering Lead · Type: Preventive

SOC 2: CC7.2 · GDPR: — · ISO 27001: A.8.17 · EU AI Act: — · Drata DCF: —

Evidence: NTP configuration

### OPS-03 — Software installation and privileged utilities

Installation of software on operational systems and use of privileged utility programs are restricted and controlled.

Frequency: Continuous · Owner: IT · Type: Preventive

SOC 2: CC6.8, CC6.1 · GDPR: Art. 32 · ISO 27001: A.8.18, A.8.19 · EU AI Act: — · Drata DCF: —

Evidence: Install restrictions; Utility access list

### OPS-04 — Web filtering

Access to malicious or prohibited websites is filtered to reduce exposure.

Frequency: Continuous · Owner: IT · Type: Preventive

SOC 2: CC6.8 · GDPR: — · ISO 27001: A.8.23 · EU AI Act: — · Drata DCF: —

Evidence: Web filter configuration

### OPS-05 — Protection during audit testing

Audit tests and assurance activities on operational systems are planned and agreed to minimise disruption and data exposure.

Frequency: Event-driven · Owner: Security Officer · Type: Preventive

SOC 2: CC4.1 · GDPR: — · ISO 27001: A.8.34 · EU AI Act: — · Drata DCF: —

Evidence: Test plans with approvals

## Incident response

### INC-01 — Incident response plan and team

An incident response plan defines roles (incident response team), severity, escalation, containment, communication, evidence handling and regulatory notification steps; reviewed annually.

Frequency: Annual review · Owner: Security Officer · Type: Corrective

SOC 2: CC7.3, CC7.4, CC7.5, CC9.1 · GDPR: Art. 33, Art. 34 · ISO 27001: A.5.24, A.5.26 · EU AI Act: — · Drata DCF: DCF-29, DCF-159, DCF-518

Evidence: Approved IR plan; IR team roster

### INC-02 — Security event tracking

Security events and incidents are recorded in a tracking system with classification, timeline, actions and closure.

Frequency: Event-driven · Owner: Security Officer · Type: Detective

SOC 2: CC7.3, CC7.4, CC7.5 · GDPR: Art. 33 · ISO 27001: A.5.25, A.5.26, A.5.28, A.6.8 · EU AI Act: — · Drata DCF: DCF-28, DCF-131

Evidence: Incident tickets with timelines

### INC-03 — Incident response testing

The incident response plan is tested at least annually (e.g. tabletop) and updated from results.

Frequency: Annual · Owner: Security Officer · Type: Detective

SOC 2: CC7.3, CC7.4, CC7.5 · GDPR: Art. 32 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-154

Evidence: Tabletop report; Plan updates

### INC-04 — Post-incident review

Significant incidents get a documented post-incident review with root cause, lessons learned and corrective actions tracked to closure.

Frequency: Event-driven · Owner: Security Officer · Type: Corrective

SOC 2: CC7.3, CC7.4, CC7.5, CC4.2 · GDPR: Art. 33 · ISO 27001: A.5.27 · EU AI Act: — · Drata DCF: DCF-30

Evidence: Post-incident reports; Corrective action tickets

### INC-05 — Personal data breach assessment and authority notification

Suspected personal data breaches are assessed for risk without delay; where required the competent supervisory authority is notified within 72 hours of awareness, with reasons for any delay.

Frequency: Event-driven · Owner: Privacy Lead / DPO · Type: Corrective

SOC 2: CC7.3, CC7.4, P6.6 · GDPR: Art. 33 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-130

Evidence: Breach assessment records; Authority notifications with timestamps

### INC-06 — Notification of individuals and customers

Affected individuals are informed without undue delay where a breach is likely to result in high risk; as processor, the organization notifies controllers without undue delay; customer contractual notice duties are met.

Frequency: Event-driven · Owner: Privacy Lead / DPO · Type: Corrective

SOC 2: CC2.3, CC7.3, CC7.4, CC7.5, P6.6 · GDPR: Art. 33, Art. 34 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-135, DCF-193

Evidence: Notification decision log; Notices sent with dates

### INC-07 — Breach register

All personal data breaches, including those not notified, are documented with facts, effects and remedial action.

Frequency: Event-driven · Owner: Privacy Lead / DPO · Type: Detective

SOC 2: CC7.3, P6.3 · GDPR: Art. 33 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-130

Evidence: Breach register

### INC-08 — Third-party breach reporting instructions

Vendors and third parties are told how and how fast to report security incidents and breaches affecting the organization's data.

Frequency: At onboarding; contract · Owner: Security Officer · Type: Preventive

SOC 2: CC2.3, CC9.2, P6.5 · GDPR: Art. 28, Art. 33 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-134

Evidence: Contract clauses or vendor communications

## Change & SDLC

### CHG-01 — SDLC and change management policy

A secure SDLC/change management policy defines change types, review, testing, approval, emergency changes and security/privacy considerations.

Frequency: Annual review · Owner: Engineering Lead · Type: Preventive

SOC 2: CC5.2, CC5.3, CC8.1 · GDPR: Art. 25, Art. 32 · ISO 27001: A.8.25 · EU AI Act: — · Drata DCF: DCF-31

Evidence: Approved SDLC/change policy

### CHG-02 — Version control

All application code and infrastructure-as-code is maintained in version control with history.

Frequency: Continuous · Owner: Engineering Lead · Type: Preventive

SOC 2: CC8.1 · GDPR: — · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-4

Evidence: Repository settings; Commit history

### CHG-03 — Peer review and approval before merge

Changes to production code require review and approval by someone other than the author, enforced by branch protection.

Frequency: Per change · Owner: Engineering Lead · Type: Preventive

SOC 2: CC8.1, CC5.1 · GDPR: Art. 25 · ISO 27001: A.8.32 · EU AI Act: — · Drata DCF: DCF-5, DCF-6

Evidence: Branch protection settings; PR approvals for sampled changes

### CHG-04 — Automated testing before deployment

Automated tests and security checks run in CI and must pass before deployment.

Frequency: Per change · Owner: Engineering Lead · Type: Preventive

SOC 2: CC8.1, PI1.3 · GDPR: — · ISO 27001: A.8.29 · EU AI Act: — · Drata DCF: —

Evidence: CI pipeline configuration; Test results for sampled changes

### CHG-05 — Restricted deployment to production

Only authorised pipelines or personnel can deploy to production; direct changes to production are prohibited or logged and reviewed.

Frequency: Continuous · Owner: Engineering Lead · Type: Preventive

SOC 2: CC5.1, CC6.1, CC8.1 · GDPR: Art. 32 · ISO 27001: A.8.32 · EU AI Act: — · Drata DCF: DCF-6

Evidence: Deployment permissions; Deployment logs

### CHG-06 — Emergency change process

Emergency changes follow an expedited path with retrospective review and approval.

Frequency: Event-driven · Owner: Engineering Lead · Type: Corrective

SOC 2: CC8.1 · GDPR: — · ISO 27001: A.8.32 · EU AI Act: — · Drata DCF: DCF-76

Evidence: Emergency change records with retrospective approval

### CHG-07 — Separate environments and test data

Development, test and production are separated; production personal or customer data is not used in non-production unless anonymised or approved with equivalent controls.

Frequency: Continuous · Owner: Engineering Lead · Type: Preventive

SOC 2: CC8.1, C1.1 · GDPR: Art. 5, Art. 25, Art. 32 · ISO 27001: A.8.31, A.8.33 · EU AI Act: — · Drata DCF: DCF-104

Evidence: Environment separation evidence; Test data procedure

### CHG-08 — Secure development training and standards

Developers follow secure coding standards and receive secure development training.

Frequency: Annual · Owner: Engineering Lead · Type: Preventive

SOC 2: CC1.4, CC8.1 · GDPR: Art. 25, Art. 32 · ISO 27001: A.8.28 · EU AI Act: — · Drata DCF: —

Evidence: Secure coding standard; Training records

### CHG-09 — Source code access restriction

Read and write access to source code, development tools and libraries is restricted and reviewed.

Frequency: Quarterly review · Owner: Engineering Lead · Type: Preventive

SOC 2: CC6.1, CC8.1 · GDPR: Art. 32 · ISO 27001: A.8.4 · EU AI Act: — · Drata DCF: —

Evidence: Repository permissions; Access reviews

### CHG-10 — Security requirements and secure architecture

Security requirements are defined for new applications and major changes; secure architecture and engineering principles are documented and applied.

Frequency: Per significant change · Owner: Engineering Lead · Type: Preventive

SOC 2: CC8.1, CC5.2 · GDPR: Art. 25, Art. 32 · ISO 27001: A.5.8, A.8.26, A.8.27 · EU AI Act: — · Drata DCF: —

Evidence: Security requirements in specs; Architecture principles; Design reviews

### CHG-11 — Outsourced development oversight

Outsourced development is governed by contract requirements, security reviews and acceptance testing.

Frequency: Per engagement · Owner: Engineering Lead · Type: Preventive

SOC 2: CC8.1, CC9.2 · GDPR: Art. 28 · ISO 27001: A.8.30 · EU AI Act: — · Drata DCF: —

Evidence: Contract security terms; Code review/acceptance records

## Continuity & availability

### BCP-01 — Business continuity and disaster recovery plan

A BC/DR plan defines critical services, RTO/RPO, roles, recovery procedures and communication; reviewed annually.

Frequency: Annual review · Owner: Operations Lead · Type: Corrective

SOC 2: A1.2, A1.3, CC5.3, CC9.1 · GDPR: Art. 32 · ISO 27001: A.5.29, A.5.30 · EU AI Act: — · Drata DCF: DCF-25, DCF-166, DCF-167

Evidence: Approved BC/DR plan

### BCP-02 — BC/DR testing

BC/DR plans are tested at least annually; results and improvements are documented.

Frequency: Annual · Owner: Operations Lead · Type: Detective

SOC 2: A1.2, A1.3, CC5.3, CC9.1, CC7.5 · GDPR: Art. 32 · ISO 27001: A.5.30 · EU AI Act: — · Drata DCF: DCF-26

Evidence: Test report with outcomes vs RTO/RPO

### BCP-03 — Backups

Production data is backed up automatically on a defined schedule, encrypted, and stored in a separate location or region.

Frequency: Daily / continuous · Owner: Engineering Lead · Type: Preventive

SOC 2: A1.2, CC9.1 · GDPR: Art. 32 · ISO 27001: A.8.13 · EU AI Act: — · Drata DCF: DCF-77, DCF-98, DCF-169

Evidence: Backup configuration; Backup job population

### BCP-04 — Backup monitoring

Backup failures alert responsible staff and are followed up.

Frequency: Continuous · Owner: Engineering Lead · Type: Detective

SOC 2: A1.2 · GDPR: Art. 32 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-99

Evidence: Backup alerts and follow-up tickets

### BCP-05 — Backup restore testing

Restores from backup are tested at least annually to confirm integrity and completeness.

Frequency: Annual or more frequent · Owner: Engineering Lead · Type: Detective

SOC 2: A1.3 · GDPR: Art. 32 · ISO 27001: A.8.13 · EU AI Act: — · Drata DCF: DCF-100

Evidence: Restore test records

### BCP-06 — Capacity and performance monitoring

Capacity and performance of system components are monitored against thresholds, with forecasting and alerting.

Frequency: Continuous · Owner: Engineering Lead · Type: Detective

SOC 2: A1.1 · GDPR: Art. 32 · ISO 27001: A.8.6 · EU AI Act: — · Drata DCF: DCF-81, DCF-82

Evidence: Monitoring dashboards and alerts; Capacity review

### BCP-07 — Redundancy and load balancing

Production uses redundant components across availability zones with load balancing/autoscaling.

Frequency: Continuous · Owner: Engineering Lead · Type: Preventive

SOC 2: A1.1, A1.2 · GDPR: Art. 32 · ISO 27001: A.8.14 · EU AI Act: — · Drata DCF: DCF-96

Evidence: Architecture configuration

## Physical

### PHY-01 — Office physical access

Office access is restricted by badges or keys, visitors are logged and escorted, and physical access is reviewed periodically.

Frequency: Continuous; annual review · Owner: Office Manager · Type: Preventive

SOC 2: CC6.4 · GDPR: Art. 32 · ISO 27001: A.7.1, A.7.2, A.7.3, A.7.4, A.7.6 · EU AI Act: — · Drata DCF: —

Evidence: Badge access lists and reviews; Visitor logs

### PHY-02 — Data center controls via subservice provider

Data center physical and environmental controls are provided by the cloud provider (carve-out); its SOC report is reviewed annually and complementary controls are operated.

Frequency: Annual · Owner: Security Officer · Type: Detective

SOC 2: CC6.4, A1.2, CC9.2 · GDPR: Art. 28, Art. 32 · ISO 27001: A.5.23, A.7.1, A.7.4, A.7.5, A.7.11, A.7.12 · EU AI Act: — · Drata DCF: —

Evidence: Cloud provider SOC 2 report and review notes

### PHY-03 — Clear desk and clear screen

Clear desk and clear screen rules protect information in workspaces and on screens.

Frequency: Continuous · Owner: Office Manager · Type: Preventive

SOC 2: CC6.4 · GDPR: Art. 32 · ISO 27001: A.7.7 · EU AI Act: — · Drata DCF: —

Evidence: Clear desk policy; Spot-check records

### PHY-04 — Equipment and facility protection

Office equipment and facilities are protected from environmental threats, power and utility failures, cabling damage and unmaintained equipment; assets off-premises are protected.

Frequency: Continuous; annual review · Owner: Office Manager · Type: Preventive

SOC 2: CC6.4, A1.2 · GDPR: Art. 32 · ISO 27001: A.7.5, A.7.8, A.7.9, A.7.11, A.7.12, A.7.13 · EU AI Act: — · Drata DCF: —

Evidence: Facility controls; Maintenance records; Off-premises asset rules

## Vendors

### VND-01 — Vendor management policy and inventory

A vendor management policy defines tiering, due diligence and review; vendors are inventoried with data access and risk tier.

Frequency: Annual review · Owner: Security Officer · Type: Preventive

SOC 2: CC9.2 · GDPR: Art. 28 · ISO 27001: A.5.19 · EU AI Act: — · Drata DCF: DCF-168

Evidence: Vendor policy; Vendor inventory with tiers

### VND-02 — Vendor due diligence

Security and privacy due diligence is performed before onboarding vendors that access data or systems.

Frequency: At onboarding · Owner: Security Officer · Type: Preventive

SOC 2: CC3.2, CC9.2 · GDPR: Art. 28 · ISO 27001: A.5.19, A.5.21 · EU AI Act: — · Drata DCF: DCF-507

Evidence: Due diligence records (questionnaires, reports, approvals)

### VND-03 — Annual vendor compliance review

Critical vendors' SOC 2/ISO reports or equivalent are reviewed at least annually, including exceptions and complementary user-entity controls.

Frequency: Annual · Owner: Security Officer · Type: Detective

SOC 2: CC2.3, CC4.1, CC6.4, CC9.2 · GDPR: Art. 28 · ISO 27001: A.5.21, A.5.22, A.5.23 · EU AI Act: — · Drata DCF: DCF-57

Evidence: Vendor report reviews; CUEC mapping

### VND-04 — Vendor agreements

Vendor contracts include security, confidentiality, breach notification, audit and data return/deletion terms appropriate to risk.

Frequency: At contract · Owner: Legal · Type: Preventive

SOC 2: CC2.3, CC3.2, CC9.2, P6.4, P6.5, CC3.4, CC6.4 · GDPR: Art. 28 · ISO 27001: A.5.20 · EU AI Act: — · Drata DCF: DCF-56

Evidence: Executed vendor agreements

### VND-05 — Data processing agreements

Processors and sub-processors sign DPAs containing Art. 28(3) terms before processing personal data.

Frequency: At contract · Owner: Legal / DPO · Type: Preventive

SOC 2: CC9.2, P6.4 · GDPR: Art. 28, Art. 29 · ISO 27001: A.5.20 · EU AI Act: — · Drata DCF: DCF-537, DCF-129, DCF-127

Evidence: Executed DPAs

### VND-06 — Sub-processor register and change notice

A sub-processor list is maintained and published to customers; changes are notified in advance with a chance to object.

Frequency: Event-driven · Owner: Legal / DPO · Type: Preventive

SOC 2: CC2.3, CC9.2, P6.1 · GDPR: Art. 28 · ISO 27001: A.5.22 · EU AI Act: — · Drata DCF: —

Evidence: Published sub-processor list; Change notifications

### VND-07 — Vendor offboarding

On vendor termination, access is revoked and organization data is returned or deleted with confirmation.

Frequency: Event-driven · Owner: Security Officer · Type: Preventive

SOC 2: CC9.2, C1.2 · GDPR: Art. 28 · ISO 27001: — · EU AI Act: — · Drata DCF: —

Evidence: Offboarding records; Deletion confirmations

### HIP-03 — Business associate agreements

Business associate agreements with required terms are executed before PHI is shared with any business associate or subcontractor, and tracked in the vendor inventory.

Frequency: At contract · Owner: Legal / Privacy Officer · Type: Preventive

SOC 2: CC9.2, P6.4, P6.5 · GDPR: — · ISO 27001: A.5.20 · EU AI Act: — · Drata DCF: DCF-195, DCF-132

Evidence: Executed BAAs; Vendor inventory PHI flag

## Confidentiality

### CNF-01 — Customer data segregation

Customer data is logically segregated (tenant isolation) so customers and staff can access only authorised data.

Frequency: Continuous · Owner: Engineering Lead · Type: Preventive

SOC 2: C1.1, CC6.1, CC6.7 · GDPR: Art. 25, Art. 32 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-61

Evidence: Tenant isolation design and tests

### CNF-02 — Confidentiality agreements

NDAs or confidentiality clauses are in place with customers, partners and vendors receiving confidential information.

Frequency: At contract · Owner: Legal · Type: Preventive

SOC 2: C1.1, CC2.3 · GDPR: Art. 28 · ISO 27001: A.6.6 · EU AI Act: — · Drata DCF: —

Evidence: Executed NDAs/contract clauses

### CNF-03 — Retention schedule and enforced deletion

A retention schedule defines retention per data category; deletion is automated or performed and recorded when periods expire.

Frequency: Continuous; annual review · Owner: Privacy Lead / DPO · Type: Preventive

SOC 2: C1.2, P4.2, P4.3 · GDPR: Art. 5, Art. 17, Art. 25 · ISO 27001: A.5.33, A.8.10 · EU AI Act: — · Drata DCF: DCF-197, DCF-101

Evidence: Retention schedule; Deletion job logs

### CNF-04 — Customer data deletion on termination

Customer data is deleted or returned within the committed period after contract end, with confirmation.

Frequency: Event-driven · Owner: Engineering Lead · Type: Preventive

SOC 2: C1.2, P4.3 · GDPR: Art. 17, Art. 28 · ISO 27001: A.8.10 · EU AI Act: — · Drata DCF: DCF-103

Evidence: Deletion requests and confirmations

### CNF-05 — Data loss prevention

Controls restrict exfiltration of confidential data (e.g. DLP rules, removable media restrictions, sharing controls).

Frequency: Continuous · Owner: IT · Type: Preventive

SOC 2: C1.1, CC6.7 · GDPR: Art. 32 · ISO 27001: A.8.12 · EU AI Act: — · Drata DCF: DCF-150

Evidence: DLP/sharing configuration; Alerts

## Processing integrity

### PIN-01 — Processing specifications

Product, data and processing specifications are documented and communicated to users.

Frequency: On change · Owner: Product · Type: Preventive

SOC 2: PI1.1 · GDPR: — · ISO 27001: — · EU AI Act: — · Drata DCF: —

Evidence: Specifications/API docs

### PIN-02 — Input validation

Inputs are validated for completeness and accuracy; rejected inputs are logged and resolved.

Frequency: Continuous · Owner: Engineering Lead · Type: Preventive

SOC 2: PI1.2 · GDPR: Art. 5 · ISO 27001: — · EU AI Act: — · Drata DCF: —

Evidence: Validation rules; Rejection logs

### PIN-03 — Processing monitoring and error handling

Processing jobs are monitored; errors are detected, corrected and reconciled.

Frequency: Continuous · Owner: Engineering Lead · Type: Detective

SOC 2: PI1.3 · GDPR: — · ISO 27001: — · EU AI Act: — · Drata DCF: —

Evidence: Job monitoring; Error queue handling; Reconciliations

### PIN-04 — Output controls

Outputs are reviewed for completeness and accuracy and delivered only to intended recipients.

Frequency: Continuous · Owner: Engineering Lead · Type: Detective

SOC 2: PI1.4 · GDPR: — · ISO 27001: — · EU AI Act: — · Drata DCF: —

Evidence: Output reconciliation; Delivery logs

### PIN-05 — Storage integrity

Stored inputs, in-process items and outputs are protected from corruption and loss (checksums, versioning, immutability).

Frequency: Continuous · Owner: Engineering Lead · Type: Preventive

SOC 2: PI1.5 · GDPR: Art. 32 · ISO 27001: — · EU AI Act: — · Drata DCF: —

Evidence: Integrity/versioning configuration

## Privacy

### PRV-01 — Records of processing activities (RoPA)

A RoPA is maintained for controller and processor activities with Art. 30 content, linked to systems and vendors, and reviewed at least annually.

Frequency: Annual; on change · Owner: Privacy Lead / DPO · Type: Preventive

SOC 2: CC2.1, P3.1 · GDPR: Art. 6, Art. 9, Art. 10, Art. 30 · ISO 27001: A.5.34 · EU AI Act: — · Drata DCF: DCF-536

Evidence: RoPA (controller and processor); Review record

### PRV-02 — Lawful basis register

Each processing purpose has a documented lawful basis; legitimate-interest assessments, special-category conditions and criminal-data authorisations are recorded.

Frequency: Annual; on change · Owner: Privacy Lead / DPO · Type: Preventive

SOC 2: P3.1 · GDPR: Art. 5, Art. 6, Art. 9, Art. 10 · ISO 27001: A.5.34 · EU AI Act: — · Drata DCF: DCF-536

Evidence: Lawful-basis register; LIAs; Art. 9/10 condition records

### PRV-03 — Privacy notices

Privacy notices with Art. 13/14 content (including rights, complaint right, transfers, retention, ADM) are provided at collection, versioned and reviewed annually.

Frequency: Annual; on change · Owner: Privacy Lead / DPO · Type: Preventive

SOC 2: CC2.3, P1.1 · GDPR: Art. 5, Art. 12, Art. 13, Art. 14, Art. 21, Art. 26, Art. 7, Art. 11, Art. 24 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-65, DCF-115, DCF-534, DCF-551, DCF-114, DCF-554

Evidence: Published notices with version history; Collection-point evidence

### PRV-04 — Consent management

Where consent is the basis, it is specific, informed, recorded with version and timestamp, as easy to withdraw as to give; children's consent rules are applied for online services.

Frequency: Continuous · Owner: Product / DPO · Type: Preventive

SOC 2: P2.1, P3.2 · GDPR: Art. 6, Art. 7, Art. 8, Art. 9 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-529, DCF-530

Evidence: Consent records; Withdrawal mechanism; Age-gating design where relevant

### PRV-05 — Cookie and tracker consent

Non-essential cookies and trackers load only after valid consent; preferences are recorded and changeable.

Frequency: Continuous · Owner: Product / DPO · Type: Preventive

SOC 2: P2.1 · GDPR: Art. 7 · ISO 27001: — · EU AI Act: — · Drata DCF: —

Evidence: Consent banner configuration; Tag firing tests

### PRV-06 — Data subject request procedure

Rights requests are received through defined channels, identity is verified proportionately, logged, and answered within one month (extended up to two further months with notice), free of charge unless manifestly unfounded or excessive.

Frequency: Event-driven · Owner: Privacy Lead / DPO · Type: Preventive

SOC 2: P5.1, P5.2, P8.1 · GDPR: Art. 11, Art. 12, Art. 15, Art. 16, Art. 17, Art. 18, Art. 19, Art. 20, Art. 21, Art. 22 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-540, DCF-541, DCF-550, DCF-549

Evidence: DSAR procedure; Request log with received/response dates; Verification records

### PRV-07 — Access and portability fulfilment

Access responses include a copy of the data and Art. 15 information; portable data is provided in a structured, machine-readable format.

Frequency: Event-driven · Owner: Privacy Lead / DPO · Type: Corrective

SOC 2: P5.1, P6.7 · GDPR: Art. 15, Art. 20 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-540, DCF-125

Evidence: Sample access/portability responses

### PRV-08 — Rectification, erasure and restriction handling

Rectification, erasure and restriction requests are executed across systems (with defined handling of backups) and communicated to recipients.

Frequency: Event-driven · Owner: Privacy Lead / DPO · Type: Corrective

SOC 2: P4.3, P5.2 · GDPR: Art. 16, Art. 17, Art. 18, Art. 19 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-531, DCF-541

Evidence: Request records; Deletion/correction evidence; Recipient notifications

### PRV-09 — Objection, marketing opt-out and automated decision safeguards

Objections are honoured; direct-marketing opt-outs are absolute and suppressed; solely automated decisions with significant effects have human review and contest options.

Frequency: Event-driven · Owner: Privacy Lead / DPO · Type: Preventive

SOC 2: P2.1 · GDPR: Art. 21, Art. 22 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-541

Evidence: Suppression lists; Objection records; ADM inventory and human review procedure

### PRV-10 — DPIA procedure

New or changed processing is screened for high risk; DPIAs are carried out with DPO advice when required; prior consultation is sought when residual risk stays high.

Frequency: Event-driven · Owner: Privacy Lead / DPO · Type: Preventive

SOC 2: CC3.2, CC3.4 · GDPR: Art. 35, Art. 36 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-538

Evidence: DPIA screening records; Completed DPIAs; Prior consultation records

### PRV-11 — Privacy by design and default review

Product and system changes affecting personal data undergo a privacy review (minimisation, defaults, pseudonymisation, retention, access).

Frequency: Per significant change · Owner: Product / DPO · Type: Preventive

SOC 2: CC8.1 · GDPR: Art. 25 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-555

Evidence: Privacy review records in SDLC; Default settings

### PRV-12 — Purpose limitation and minimisation review

Collected data fields and processing purposes are reviewed at least annually to confirm they remain necessary and compatible.

Frequency: Annual · Owner: Privacy Lead / DPO · Type: Detective

SOC 2: P3.1, P4.1 · GDPR: Art. 5, Art. 11, Art. 25, Art. 24 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-117, DCF-120, DCF-121

Evidence: Annual purpose/minimisation review

### PRV-13 — Data protection officer

A DPO is designated where required (or the assessment that one is not required is documented), is independent, reports to top management, and contact details are published and notified to the authority.

Frequency: Annual review · Owner: CEO · Type: Preventive

SOC 2: CC1.3 · GDPR: Art. 37, Art. 38, Art. 39 · ISO 27001: — · EU AI Act: — · Drata DCF: —

Evidence: DPO appointment or assessment; Published contact; Authority notification

### PRV-14 — EU/EEA representative

Where Art. 3(2) applies to a non-EU entity, an EU representative is designated in writing and named in notices.

Frequency: On change · Owner: Legal · Type: Preventive

SOC 2: CC1.3 · GDPR: Art. 27 · ISO 27001: — · EU AI Act: — · Drata DCF: —

Evidence: Representative appointment

### PRV-15 — International transfer mechanisms

Transfers outside the EEA (incl. remote access and onward transfers) are recorded with their mechanism (adequacy/DPF, SCCs with TIA, BCRs or documented derogation).

Frequency: Per transfer; annual review · Owner: Privacy Lead / DPO · Type: Preventive

SOC 2: CC9.2, P6.1 · GDPR: Art. 44, Art. 45, Art. 46, Art. 47, Art. 49 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-532

Evidence: Transfer register; SCCs; Transfer impact assessments

### PRV-16 — Government and law-enforcement request handling

Requests from authorities for personal data are validated, legally assessed (incl. Art. 48), minimised, logged and, where allowed, notified to the customer/individual.

Frequency: Event-driven · Owner: Legal · Type: Preventive

SOC 2: P6.2 · GDPR: Art. 48 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-535

Evidence: Request procedure; Request log

### PRV-17 — Processor obligations

When acting as processor, the organization processes only on documented instructions, flags unlawful instructions, assists controllers with rights, security, DPIAs and breaches, and deletes or returns data at contract end.

Frequency: Continuous · Owner: Legal / DPO · Type: Preventive

SOC 2: CC2.3, P6.4 · GDPR: Art. 28, Art. 29, Art. 32 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-537

Evidence: Customer DPA; Assistance records

### PRV-18 — Joint controller arrangements

Joint controller relationships are documented in an arrangement allocating responsibilities, with its essence available to individuals.

Frequency: On change · Owner: Legal · Type: Preventive

SOC 2: CC2.3 · GDPR: Art. 26 · ISO 27001: — · EU AI Act: — · Drata DCF: —

Evidence: Joint controller arrangements

### PRV-19 — Supervisory authority cooperation

Requests from supervisory authorities are handled through a defined procedure and logged.

Frequency: Event-driven · Owner: Privacy Lead / DPO · Type: Corrective

SOC 2: CC2.3, P8.1 · GDPR: Art. 31 · ISO 27001: — · EU AI Act: Art. 21 · Drata DCF: DCF-535

Evidence: Regulator correspondence log

### PRV-20 — Data accuracy

Mechanisms let individuals and staff keep personal data accurate and up to date.

Frequency: Continuous · Owner: Product · Type: Preventive

SOC 2: P7.1 · GDPR: Art. 5, Art. 16 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-126

Evidence: Self-service update features; Data quality checks

### PRV-21 — Pseudonymisation and anonymisation standard

A standard defines when and how personal data is pseudonymised or anonymised, including re-identification risk checks.

Frequency: Annual review · Owner: Privacy Lead / DPO · Type: Preventive

SOC 2: C1.1 · GDPR: Art. 11, Art. 25, Art. 32 · ISO 27001: A.8.11 · EU AI Act: — · Drata DCF: —

Evidence: Standard; Examples of application

### PRV-22 — Privacy inquiries and complaints

Privacy inquiries and complaints are logged, answered and escalated; individuals are told of their right to complain to the authority.

Frequency: Event-driven · Owner: Privacy Lead / DPO · Type: Corrective

SOC 2: P8.1 · GDPR: Art. 12, Art. 77 · ISO 27001: — · EU AI Act: — · Drata DCF: —

Evidence: Complaint log with outcomes

### PRV-23 — Recipient and disclosure register

Recipients and disclosures of personal data are recorded to support access requests, Art. 19 notifications and accounting of disclosures.

Frequency: Continuous · Owner: Privacy Lead / DPO · Type: Detective

SOC 2: P6.1, P6.2, P6.7 · GDPR: Art. 15, Art. 19, Art. 30 · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-531, DCF-128

Evidence: Recipient/disclosure register

### PRV-24 — Privacy program monitoring

The DPO or privacy lead monitors compliance at least annually (audits, KPIs on requests and breaches) and reports to management.

Frequency: Annual · Owner: Privacy Lead / DPO · Type: Detective

SOC 2: CC4.1, P8.1 · GDPR: Art. 24, Art. 39 · ISO 27001: — · EU AI Act: — · Drata DCF: —

Evidence: Privacy compliance report; Management reporting

### PRV-25 — Security of processing assessment

Technical and organisational measures for personal data are documented, tied to risk, and their effectiveness is tested regularly.

Frequency: Annual · Owner: Security Officer / DPO · Type: Detective

SOC 2: CC5.1, CC4.1 · GDPR: Art. 32 · ISO 27001: A.5.34 · EU AI Act: — · Drata DCF: DCF-13

Evidence: TOMs document; Testing evidence

### HIP-01 — HIPAA permitted uses and disclosures

PHI is used and disclosed only as permitted by the Privacy Rule or authorisation, limited to the minimum necessary; individuals' Privacy Rule rights (access within 30 days, amendment, accounting of disclosures, restrictions, confidential communications) are honoured.

Frequency: Continuous · Owner: Privacy Officer · Type: Preventive

SOC 2: P4.1, P5.1, P6.1, P6.7 · GDPR: — · ISO 27001: A.5.34 · EU AI Act: — · Drata DCF: DCF-192

Evidence: Uses and disclosures policy; Minimum-necessary role definitions; Rights request log

### HIP-02 — Notice of Privacy Practices

Covered entities publish a Notice of Privacy Practices with required content, keep it current (incl. the 2026 Part 2 update), and obtain acknowledgment of receipt where required.

Frequency: On change · Owner: Privacy Officer · Type: Preventive

SOC 2: P1.1 · GDPR: — · ISO 27001: — · EU AI Act: — · Drata DCF: DCF-112

Evidence: Current NPP with version history; Acknowledgment records

### CCP-01 — Opt-out of sale/sharing and limit use of sensitive PI

Where personal information is sold or shared or sensitive PI is used beyond permitted purposes, consumers get 'Do Not Sell or Share' / 'Limit' links or alternatives, opt-out preference signals (Global Privacy Control) are honoured, and opt-outs are processed within 15 business days.

Frequency: Continuous · Owner: Privacy Lead · Type: Preventive

SOC 2: P2.1 · GDPR: Art. 21 · ISO 27001: A.5.34 · EU AI Act: — · Drata DCF: DCF-552

Evidence: Opt-out links and flows; GPC handling test; Opt-out request log

## AI governance (EU AI Act)

### AI-01 — AI system inventory and role classification

All AI systems and GPAI models developed, used or offered are inventoried with intended purpose, the organization's role (provider/deployer/importer/distributor) and EU nexus, reviewed on change.

Frequency: On change; annual review · Owner: AI Governance Lead · Type: Preventive

SOC 2: CC2.1, CC3.2 · GDPR: Art. 30 · ISO 27001: — · EU AI Act: Art. 25 · Drata DCF: —

Evidence: AI inventory; Role determination per system

### AI-02 — Risk classification and prohibited-practice screening

Each AI system is screened against prohibited practices and classified (high-risk under Annex I/III, Art. 6(3) derogation documented, transparency-only, minimal).

Frequency: Before use; on change · Owner: AI Governance Lead · Type: Preventive

SOC 2: CC3.2 · GDPR: Art. 35 · ISO 27001: — · EU AI Act: Art. 5, Art. 6 · Drata DCF: —

Evidence: Classification records; Art. 6(3) assessments

### AI-03 — AI literacy programme

Staff and others operating or using AI systems on the organization's behalf receive AI literacy measures proportionate to their role and the systems used.

Frequency: At onboarding; annual · Owner: AI Governance Lead · Type: Preventive

SOC 2: CC1.4, CC2.2 · GDPR: — · ISO 27001: — · EU AI Act: Art. 4 · Drata DCF: —

Evidence: AI literacy materials; Completion records

### AI-04 — AI transparency notices and content marking

People are told when they interact with AI; synthetic content is marked machine-readably; deepfakes and AI-generated public-interest text are disclosed; emotion recognition/biometric categorisation is disclosed.

Frequency: Continuous · Owner: Product · Type: Preventive

SOC 2: CC2.3 · GDPR: Art. 13, Art. 14 · ISO 27001: — · EU AI Act: Art. 50 · Drata DCF: —

Evidence: Disclosure UX; Marking/watermark configuration

### AI-05 — AI risk management and data governance

Providers of high-risk AI run a lifecycle risk management system and data governance (quality, representativeness, bias examination) with testing.

Frequency: Lifecycle · Owner: AI Governance Lead · Type: Preventive

SOC 2: CC3.2, PI1.2 · GDPR: Art. 5, Art. 25, Art. 35 · ISO 27001: — · EU AI Act: Art. 9, Art. 10, Art. 15 · Drata DCF: —

Evidence: Risk management file; Data governance records; Test reports

### AI-06 — AI technical documentation, QMS and conformity

For high-risk AI, Annex IV technical documentation and a QMS are maintained, conformity assessment completed, declaration of conformity issued, CE marking applied, systems registered and documentation kept 10 years.

Frequency: Lifecycle · Owner: AI Governance Lead · Type: Preventive

SOC 2: CC5.3, CC8.1 · GDPR: — · ISO 27001: — · EU AI Act: Art. 11, Art. 13, Art. 16, Art. 17, Art. 18, Art. 22, Art. 43, Art. 47, Art. 48, Art. 49 · Drata DCF: —

Evidence: Annex IV documentation; QMS manual; Declaration of conformity; EU database registration

### AI-07 — Human oversight

High-risk AI is designed and operated with competent, authorised human oversight able to interpret, override and stop outputs; deployer overseers are assigned and trained.

Frequency: Continuous · Owner: System owner · Type: Preventive

SOC 2: CC5.1 · GDPR: Art. 22 · ISO 27001: — · EU AI Act: Art. 13, Art. 14, Art. 26 · Drata DCF: —

Evidence: Oversight design; Assigned overseers and training

### AI-08 — AI logging and monitoring

AI system events are logged automatically, logs kept at least 6 months, and operation monitored for risks, drift and accuracy.

Frequency: Continuous · Owner: Engineering Lead · Type: Detective

SOC 2: CC7.2, PI1.3 · GDPR: Art. 32 · ISO 27001: — · EU AI Act: Art. 12, Art. 15, Art. 19, Art. 26 · Drata DCF: —

Evidence: Log configuration and retention; Monitoring dashboards

### AI-09 — Post-market monitoring and serious incident reporting

Providers run post-market monitoring; serious incidents are reported within 15 days (2 days widespread/critical infrastructure; 10 days death); deployers inform providers of risks and incidents.

Frequency: Continuous; event-driven · Owner: AI Governance Lead · Type: Corrective

SOC 2: CC7.3, CC7.4 · GDPR: Art. 33 · ISO 27001: — · EU AI Act: Art. 20, Art. 21, Art. 55, Art. 72, Art. 73 · Drata DCF: —

Evidence: Post-market monitoring plan; Incident reports with timestamps

### AI-10 — Fundamental rights impact assessment

Deployers in scope of Art. 27 complete an FRIA before first use and notify the market surveillance authority.

Frequency: Before first use; on change · Owner: AI Governance Lead · Type: Preventive

SOC 2: CC3.2 · GDPR: Art. 35 · ISO 27001: — · EU AI Act: Art. 27 · Drata DCF: —

Evidence: FRIA; Authority notification

### AI-11 — AI value-chain and GPAI obligations

Contracts and reviews track AI vendors' obligations, Art. 25 provider-switch triggers, GPAI documentation and downstream information; GPAI providers keep documentation, copyright policy and training-data summary.

Frequency: At contract; annual · Owner: Legal · Type: Preventive

SOC 2: CC9.2 · GDPR: Art. 28 · ISO 27001: — · EU AI Act: Art. 23, Art. 24, Art. 25, Art. 51, Art. 53, Art. 54, Art. 55 · Drata DCF: —

Evidence: AI vendor reviews; GPAI documentation; Copyright policy

### AI-12 — Affected-person information and explanation

Workers' representatives and affected persons are informed about high-risk AI use, and explanations of the AI's role in decisions are provided on request.

Frequency: Event-driven · Owner: System owner · Type: Corrective

SOC 2: P1.1 · GDPR: Art. 13, Art. 15, Art. 22 · ISO 27001: — · EU AI Act: Art. 26, Art. 86 · Drata DCF: —

Evidence: Notices to workers/affected persons; Explanation request records
