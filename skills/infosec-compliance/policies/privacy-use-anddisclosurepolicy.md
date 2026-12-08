# Privacy, Use, and Disclosure Policy for [Organization]

> Policy template from the organization's Drata-generated policy set. Organization names, people, contacts and version history were removed and replaced with placeholders. Treat as a starting point: adapt scope, roles, tools and timelines, then approve and version it in the organization's own system.

- Category: Privacy
- Source label: privacy-use-anddisclosurepolicy-v1-3
- Library controls: PRV-01, PRV-17, PRV-23
- SOC 2: CC2.1, CC2.3, P3.1, P6.1, P6.2, P6.4, P6.7
- GDPR: Art. 6, Art. 9, Art. 10, Art. 15, Art. 19, Art. 28, Art. 29, Art. 30, Art. 32

---

Privacy, Use, and Disclosure Policy for [Organization]
____________________________________________________________________________
1. Background & Purpose
[Organization] ([Organization]) is a Robotic Process Automation (RPA) orchestration software that enables businesses
to optimize workflows using system metadata (e.g., queue sizes, session times, bot availability).
[Organization] does not access, process, or store:
❌Protected Health Information (PHI) under HIPAA.
❌Personal Data of EU Residents under GDPR.
❌Sensitive Operational Data under SOC 2.
How [Organization] Handles Data
• [Organization] software runs within the client’s environment and only processes metadata related to automation
workflows.
• [Organization] employees do not have access to this metadata unless logs are explicitly shared by a client for
troubleshooting or support.
This policy outlines how [Organization] ensures privacy, security, and compliance while orchestrating automation.
2. Scope
This policy applies to:
✅[Organization]’s software, which operates independently within client environments.
✅Third-party vendors who provide infrastructure for [Organization].
✅Enterprise clients that use [Organization] for RPA orchestration.
Since [Organization] does not process PHI, Personal Data, or sensitive operational data, compliance with HIPAA, GDPR,
and SOC 2 is limited to software security and orchestration best practices.
3. Definitions
Key Terms
🔹 Metadata – Non-sensitive system data used for automation (e.g., queue lengths, session timestamps).
🔹RPA Process – An automated workflow executed by bots, orchestrated by [Organization].
🔹Client-Controlled Data – Any data processed within a client’s system, which [Organization] does not access.
🔹Support Logs – Metadata logs that may be shared by clients for troubleshooting purposes.
4. Legal & Regulatory Compliance
[Organization] follows security best practices but is not directly subject to HIPAA, GDPR, or SOC 2 for data handling:
HIPAA (Health Insurance Portability and Accountability Act)
✅ [Organization] is not a Business Associate because it does not access PHI.
✅Clients remain responsible for ensuring HIPAA compliance if their RPA processes handle PHI.
GDPR (General Data Protection Regulation)
✅ [Organization] does not process Personal Data of EU users.
✅ If clients use [Organization] in an environment containing EU Personal Data, they are responsible for compliance.
✅[Organization] may sign a Data Processing Agreement (DPA) upon client request, confirming its role as an
orchestration tool without access to personal data.
SOC 2 (Service Organization Controls)
✅ [Organization] does not process sensitive operational data, but it follows SOC 2-aligned security practices to ensure
software integrity.
✅ Clients managing sensitive data must implement their own access controls.
5. Roles & Responsibilities
🔹 Privacy & Security Officers: Ensure [Organization]’s software meets security best practices.
🔹Enterprise Clients: Responsible for data privacy and security within their environments.
🔹Third-Party Vendors: Provide infrastructure that must meet [Organization]’s security standards.
6. Data Handling & Privacy
[Organization]’s software processes metadata but does not access client data.
7. Security & Access Controls
Even though [Organization] does not process sensitive data, it maintains SOC 2-aligned security controls to protect
metadata and support logs:
✅ Access Control & Role-Based Access (RBAC)
• Metadata remains within the client’s environment.
Data Type Does [Organization]
Software Process
It?
Do Employees Access It? Handling Approach
PHI (HIPAA) ❌ No ❌ No Clients manage PHI
independently.
Personal Data (GDPR) ❌ No ❌ No Clients manage GDPR
compliance.
Sensitive Data (SOC 2) ❌ No ❌ No [Organization] orchestrates metadata
only.
Metadata (Queue sizes, session
times) ✅ Yes ❌ No, unless shared for
support
Used only for automation, it
remains within client
environment.
Support Logs (Metadata shared
by clients for troubleshooting) ✅ Yes ✅ Yes, but only when
explicitly shared by a client
Logs are handled securely with
access controls.
• [Organization] employees do not access metadata unless logs are explicitly shared for support.
• Support logs are only accessed by authorized personnel and are logged.
✅ Encryption & Secure Infrastructure
• Data at Rest: AES-256 encryption (if applicable).
• Data in Transit: TLS 1.2+ encryption.
✅ Logging & Monitoring
• Audit logs are maintained for system access and support log retrieval.
• No logging of PHI, personal data, or sensitive operational data.
✅ Client Responsibility for Sensitive Data
• If clients use [Organization] for RPA involving sensitive data, they must configure access controls accordingly.
8. Data Breach Notification
Since [Organization] does not process sensitive data, breach notifications are limited to software infrastructure issues:
✅ If [Organization]'s system is compromised (e.g., unauthorized access to support logs), affected clients will be notified.
✅If a client’s RPA process handling PHI or personal data is breached, [Organization] is not responsible, and the client
must follow their regulatory obligations.
9. Privacy Notice & Client Responsibilities
[Organization]’s Privacy Notice includes:
• How metadata is used for orchestration.
• No access to PHI or personal data.
• Client obligations to configure secure RPA workflows.
Privacy notices are updated annually and within 60 days of major changes.
10. Employee Training & Compliance
✅ Annual security training on software privacy and risk management.
✅Sanctions for non-compliance: Violations of security policies may result in termination.
✅No retaliation policy: Employees are protected when reporting security concerns.
11. Contact Information & Questions
For privacy concerns, contact our operations manager [Name]:
📧 Email: [contact email]
12. Policy Review & Updates
This policy is reviewed annually to ensure alignment with security best practices and regulatory changes.
Summary
✅Metadata remains within the client’s environment unless explicitly shared for support.
✅[Organization] employees do not access metadata unless troubleshooting logs are sent.
✅[Organization] does not handle PHI, personal data, or sensitive operational data.
✅Security measures are in place for support logs.
Policy version history
Policy details
Policy name
Privacy, Use, and Disclosure Policy
Renewal date
October 14, 2026
Description
The Privacy, Use, and Disclosure Policy covers the HIPAA Privacy Rule and ensures protected health information (PHI) is only released
with proper documentation to authorized parties.
