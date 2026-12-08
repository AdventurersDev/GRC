# Backup Policy

> Policy template from the organization's Drata-generated policy set. Organization names, people, contacts and version history were removed and replaced with placeholders. Treat as a starting point: adapt scope, roles, tools and timelines, then approve and version it in the organization's own system.

- Category: Continuity
- Source label: backuppolicy-v3
- Library controls: BCP-03, BCP-04, BCP-05
- SOC 2: A1.2, A1.3, CC9.1
- GDPR: Art. 32

---

Backup Policy
for [Organization]
__________________________________________________
Purpose
The purpose of this document is to inform our customer, employees and stakeholders that their data is safe with us.
Complete backups are performed weekly on internal data to protect the confidentiality, integrity, and availability of
data, both for [Organization] and [Organization]’s customers. This is to assure that data remains available when it’s needed and in
the case of a disaster. [Organization] does not store customer data.
For the [Organization] software, an Escrow Account is used for safeguarding of the code - in addition to automatic backup
controls in the Jira development tools.
Policy
The [Organization] policy requires that:
• Data should be classified at time of creation or acquisition according to the Data Classification Policy
• Only code is considered critical and inventory and a data map of all critical data are maintained.
• All business data should be stored or replicated into a company controlled repository, including data on end-
user computing systems.
• Data is backed up weekly.
• Data retention is in line with any and all applicable regulatory and contractual requirements. More
specifically,
◦ Data and records belonging to [Organization] customers must be retained per [Organization] product terms and
conditions and/or specific contractual agreements.
◦ By default, all security documentation and audit trails are kept for a minimum of seven years, unless
otherwise specified by [Organization]’s Data Classification Policy, specific regulations, or contractual
agreement.
Backup and Recovery
Customer Data
[Organization] does not store customer data .
[Organization] performs automatic backups of all system data to protect against catastrophic loss due to unforeseen events
that impact the organization.
An automated process will back up all data. By default, data will be backed up weekly. The backups are encrypted in
the same way as live production data. Backups are monitored and alerted by Jira. Backup failures trigger an incident
by alerting the Security Officer.
Source Code
[Organization] stores its source code in git repositories hosted by Code keeper. Source code repositories are backed up to [Organization]’s account on a monthly basis. In the event that Code keeper suffers a catastrophic loss of data, source code will
be restored from the backups in Jira .
Version Date Updates Actioned Reviewed
1.00 19.05.2023 Created EP TG
1.1 08.03.2024 Revised EP TG
2.1 27.03.2025 Renewed - no major updates EP TG
2.2 13.06.2025 Slight changes to text, but no major changes EP TG
Policy version history
Policy details
Policy name
Backup Policy
Renewal date
June 12, 2026
Description
A backup policy is a pre-defined, set schedule whereby information from business applications are copied to ensure data recoverability in
the event of accidental data deletion, corrupted information or some kind of a system outage.
