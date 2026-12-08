# Data Classification Policy for [Organization]

> Policy template from the organization's Drata-generated policy set. Organization names, people, contacts and version history were removed and replaced with placeholders. Treat as a starting point: adapt scope, roles, tools and timelines, then approve and version it in the organization's own system.

- Category: Security
- Source label: dataclassificationpolicy-v3
- Library controls: AST-02, CNF-03, CRY-01
- SOC 2: C1.1, C1.2, CC2.1, CC6.1, CC6.6, CC6.7, P4.2, P4.3
- GDPR: Art. 5, Art. 9, Art. 17, Art. 25, Art. 32, Art. 34

---

Data Classification Policy for [Organization]
_____________________________________________________________________________________
1. Purpose
The purpose of this policy is to ensure that all data managed by [Organization] is classified, protected, and handled
according to regulatory requirements and industry best practices, including:
• SOC 2 (Security, Availability, Confidentiality)
• HIPAA (Protected Health Information - PHI)
• GDPR (Personal Data of EU residents)
This policy applies to all employees, contractors, and third-party service providers handling data within [Organization]'s
systems, whether on-premise or cloud-based.
2. Scope
This policy applies to:
✅ [Organization]'s internal data (business records, software metadata, logs)
✅ Client data processed within [Organization]'s systems
✅ Third-party vendors managing [Organization]-related data
[Organization] does not directly process, store, or access:
❌ Protected Health Information (PHI) under HIPAA
❌ Personally Identifiable Information (PII) under GDPR
❌ Sensitive operational data of clients
on behalf of its customers.
3. Data Classification Levels
All data within [Organization]’s environment is categorized into four levels:
Classific
ation
Definition Examples Handling Requirements
Restricte
d
Data that, if exposed, could cause
regulatory penalties, financial loss, or
security breaches.
PHI (if ever received via support logs),
PII (if processed), encryption keys,
security credentials.
🔹 Encryption Required
(AES-256)
🔹 Access Control (Role-
Based)
🔹 Strict Logging &
Monitoring
🔹 Retention Policy
Applied
Confide
ntial
Business-sensitive data that must be
protected from unauthorized access.
Customer account details (non-PII),
metadata logs, internal security policies.
🔹 Access Limited to
Authorized Employees
🔹 Encrypted in Transit
(TLS 1.2+)
🔹 Logged and Audited
Internal Non-public, but not highly sensitive Internal meeting notes, process 🔹 Limited Access
4. Handling of Sensitive Data (SOC 2, HIPAA, GDPR Compliance)
4.1 Protected Health Information (PHI) – HIPAA Compliance
• [Organization] does not directly store or process PHI.
• PHI in client workflows remains within the client’s control (for on-prem versions).
• If PHI is inadvertently received via a support request, it must:
✅ Be immediately identified and deleted.
✅ Not be stored, shared, or processed.
✅ Clients must sign a Business Associate Agreement (BAA) if PHI is expected in any logs.
4.2 Personal Data (PII) – GDPR Compliance
• [Organization] does not store personal data of EU users except for name and address for business purposes and for
employees to be able to pay salaries.
• If any PII (e.g., usernames, IP addresses) is logged, clients must:
✅ Use a Data Processing Agreement (DPA) with [Organization].
✅ Request data deletion upon user request (Right to Erasure).
✅ Ensure GDPR-compliant access controls for stored logs.
4.3 Metadata & Client Data (SOC 2 Compliance)
• Metadata stored in [Organization] Cloud (queue sizes, session times, bot logs) is protected via:
✅ Encryption at rest (AES-256) and in transit (TLS 1.2+)
✅ Access logging & auditing
✅ Retention policies limiting storage duration
5. Data Access & Security Controls
To comply with SOC 2, HIPAA, and GDPR, [Organization] enforces:
✅ Role-Based Access Controls (RBAC):
Only authorized users can access Restricted and Confidential data. The same controls are available in the [Organization]
software.
✅ Multi-Factor Authentication (MFA):
Required for access to sensitive logs and support requests.
✅ Encryption Standards:
• Data at Rest: AES-256
• Data in Transit: TLS 1.2+
✅ Audit Logging: All access to Restricted and Confidential data is logged and monitored.
6. Data Retention & Deletion Policy
Classific
ation
Definition Examples Handling Requirements
Use business information. documentation, team emails. 🔹 No External Sharing
without approval
Public Information that is freely available
and does not require protection.
Marketing materials, public reports, blog
posts. 🔹 No Restrictions
📌 Client Responsibility:
Clients must configure their own data retention policies to comply with industry regulations.
7. Incident Response & Breach Notification (SOC 2, HIPAA, GDPR)
If [Organization] detects a data breach involving sensitive data, it will:
1. Investigate & Contain the incident within 24 hours.
2. Notify affected clients within required timeframes:
3. Provide full audit logs and remediation steps.
• HIPAA: Within 60 days (if PHI is involved).
• GDPR: Within 72 hours (if EU personal data is impacted).
• SOC 2: Immediate response per incident management policy.
8. International Data Transfers (GDPR Compliance)
If [Organization] Cloud processes metadata outside the EU, the following safeguards apply:
✅ Standard Contractual Clauses (SCCs) are used for EU-U.S. transfers.
✅ All cloud storage providers comply with GDPR security requirements.
✅ Clients can request a Data Processing Agreement (DPA) for legal assurance.
📌 If no personal data is stored, this section may not apply.
9. Employee Training & Compliance
✅ Annual security training on SOC 2, HIPAA, and GDPR best practices.
✅ Employees must complete mandatory privacy awareness training.
✅ Violations of this policy may result in disciplinary action.
10. Policy Review & Updates
• This policy is reviewed annually and updated as necessary to reflect regulatory changes.
• Any significant changes will be communicated to clients and stakeholders.
Data Type Retention
Period
Deletion Method
Metadata Logs (Queue sizes, Session times,
etc.) 90 days Automatic deletion after 90 days.
Support Logs (if shared by clients) 90 days Deleted unless explicitly retained for
troubleshooting.
PHI (if mistakenly received) Immediate Secure deletion required.
Personal Data (PII) under GDPR Per client
request Right to Erasure applied upon request.
Policy version history
Policy details
Policy name
Data Classification Policy
Renewal date
June 12, 2026
Description
The Data Classification Policy defines the high level objectives and implementation instructions for the company's data classification
scheme.
