# Asset Management Policy for [Organization]

> Policy template from the organization's Drata-generated policy set. Organization names, people, contacts and version history were removed and replaced with placeholders. Treat as a starting point: adapt scope, roles, tools and timelines, then approve and version it in the organization's own system.

- Category: Security
- Source label: assetmanagementpolicy-v3
- Library controls: AST-01, AST-02, AST-03, AST-04, CFG-01
- SOC 2: C1.1, C1.2, CC2.1, CC6.1, CC6.4, CC6.5, CC6.7, CC6.8, CC7.1, CC8.1, P4.3
- GDPR: Art. 5, Art. 9, Art. 25, Art. 32

---

Asset Management Policy for [Organization]
_____________________________________________________________________________________________
Purpose
The purpose of this policy is to define requirements for managing and properly tracking assets owned, managed, and
under the control of [Organization] through our lifecycle from initial acquisition to final disposal.
Roles and Responsibilities
R= Responsible, A= Accountable, C= Consulted, I= Informed
The Security Officer is responsible for keeping the Asset Management Policy up to date.
IT Manager /Security Officer (R) , Engineering Lead (C)
Policy
Physical and Virtual Asset Standard
[Organization] will ensure the proper management of assets to maximize information security. The following procedures will
be enforced as applicable to [Organization]'s assets to ensure proper maintenance, tracking, monitoring, and handling of
assets:
• A detailed asset inventory will be maintained to track and monitor assets. This inventory will be maintained in
Drata.
◦ All significant assets will be accounted for on the inventory.
◦ Items can be excluded from the inventory if they carry very low purchase/replacement costs
(including time and labor needed to install and configure) and pose little or no risk to business
operations or compliance status.
• Each significant asset will be associated with an identifier and the proper classification when applicable.
◦ Details should include a description of the type of asset, the make/model of the asset, technical
specifications, license details, and versions of the software packages or operating systems.
◦ Items can be excluded from the inventory if they carry very low purchase/replacement costs
(including time and labor needed to install and configure) and pose little or no risk to business
operations or compliance status. Assets that contain, store, or handle information, will be classified
per the Data Classification Policy.
• Temporary or permanent copies of information will be at a level consistent with the protection of the original
information.
• Access to each asset will be restricted based on the asset’s classification.
• A record of authorized recipients of assets will be established and maintained.
• The disposal/replacement of physical and virtual assets will be tracked, whether it is due to depreciation,
expiring leases or agreements, obsolescence/end of support, loss, or other reasons.
• A reporting function will support auditing and monitoring for IT compliance with this standard.
Asset Inventory Standard
An asset inventory process must be in place to support the technological management of critical business processes and
to meet legal and regulatory requirements. The inventory process will also support the discovery, management and
replacement/ disposal of all assets. It will further facilitate the identification and removal of any illegal or unauthorized
software, asset, or processes found in the [Organization] environment. To accomplish these goals, all physical and virtual
assets under [Organization] management or control will be listed in an inventory that will include:
• Unique identifier or name of the asset
• Description of the asset
• Purpose of the asset and the role the asset has in supporting critical business processes and in meeting legal or
regulatory requirements, if applicable
• Entity responsible for the asset
• Assets that contain sensitive information (e.g., PHI, personal data, etc.) shall be clearly designated as such for
the purposes of tracking
• Classification of the asset, if applicable, as prescribed in the Data Classification Policy
Asset Ownership
[Organization] will assign an owner to each asset when the asset is created or transferred to [Organization] . The asset owner can be
an individual or an entity with approved management responsibility to control the whole lifecycle of the asset; the asset
owner will not necessarily have property rights to the asset.
The asset owner will be responsible for the proper management of the asset over the asset’s entire lifecycle, or until a
new owner is assigned to the asset. The asset owner will:
• Ensure that assets are inventoried.
• Ensure that assets are appropriately classified and protected.
• Define and periodically review access restrictions and classification to important assets, taking into account
applicable access control policies.
• Ensure proper handling when the asset is deleted/destroyed.
Physical Asset Inventory
[Organization] leverages a SaaS-based asset management system, HR Bamboo, to maintain inventory of all company owned
physical computing equipment, including but not limited to:
• Laptops
• Mobile phones
• Other devices
All company-owned devices are subject to a complete data wipe if deemed necessary, such as in the case of device
infection or repurpose. This data wipe will be carried out by the IT manager.
Digital Asset Inventory
[Organization] uses Drata’s automated system to query across our cloud-based infrastructure to obtain detailed records of all
digital assets, including but not limited to:
• Laptops
• Virtual machines
• Virtual servers
• Virtual repositories
• Security agents
• Source code repositories
• User accounts
The records are stored in a database system maintained by [Organization]. Records are tagged with owner/project and
classification when applicable. All records are kept up to date through automation via Drata.
Asset Retirement Standard
The information resource owner determines when an asset is no longer needed or is obsolete and can be retired. If the
asset to be replaced/retired supports mandatory legal and regulatory requirements of critical business processes, the
information resource owner must ensure that any replacement asset can support these processes before the current asset
is retired.
Before retiring/replacing any asset that retains data, data retention requirements for all data stored or managed by that
asset must be reviewed, and a plan for complying with all applicable data retention requirements must be developed
and executed. This is particularly important for assets that manage data subject to legal/regulatory scrutiny. Any data
subject to data retention requirements must be migrated to an appropriate destination and tested for appropriateness,
completeness, accessibility and retrievability from the destination before the original data is deleted from the original
asset as part of the system retirement process.
System Hardening Standards
Device Best Practices and Hardening Standards
• Manufacturer-provided hardening and best practice guides will be employed to ensure all device installation
is properly guarded from vulnerabilities and unauthorized attempts to access the systems.
◦ Center for Internet Security (CIS) benchmarks are utilized where possible for system hardening
guidance. (https://www.cisecurity.org/cis-benchmarks/)
• Vendor supplied defaults, including usernames, passwords, and any other common settings that may result in
unauthorized attempts to access the systems, will be changed in accordance with hardening guides.
• Insecure and unnecessary communication protocols are disabled.
• Local passwords, when required, will be randomly generated and securely stored in the approved password
management system.
• Current patches will be installed.
• Malware protection will be implemented.
• Logging will be enabled.
• Two-factor authentication should be used whenever available/supported on the device platform.
Infrastructure Configuration and Maintenance
• Internal Workstation
◦ Operating system patches/upgrades are evaluated periodically.
◦ Operating system and security patches/upgrades are installed based on their criticality.
◦ Operating system patches/upgrades are installed during off-peak hours to minimize the disruption to
business processes.
◦ All workstations will be delivered with a screen lock policy, ensuring screen lock after 15 minutes
of inactivity.
• Internal Infrastructure Patching
◦ Infrastructure (routers, switches, virtual hosts, etc.) patches/upgrades are evaluated as they come
available from vendors.
◦ Infrastructure patches/upgrades are installed based on their criticality.
◦ Infrastructure patches/upgrades are reviewed and approved via a lab environment when possible/
practical.
◦ Infrastructure patches/upgrades are installed during off-peak hours to minimize the disruption to
business processes.
◦ When applicable, redundant systems are patched/upgraded one device at a time to ensure no impact
to shared services.
◦ Networking hardware/software updates follow the regular change management procedures.
• Infrastructure Support Documentation
◦ A network diagram is available to all appropriate service personnel and is kept current.
◦ Configuration standards for the setup of all infrastructure devices are in place and are formally
documented as necessary.
• Endpoint Security/Threat detection
◦ Controls are in place to restrict the use of removable media to authorized personnel
◦ Antivirus and anti-malware tools are deployed on end-point devices (e.g., workstations, laptops, and
mobile devices).
◦ Antivirus and anti-malware tools are configured to automatically receive updates, run scans and alert
appropriate personnel of viruses or malware.
Capacity Management
Capacity requirements of systems is not applicable as all code is produced in the cloud not using any system. This is
only relevant for our customers who are implementing [Organization] in their own environment. One of the features of [Organization] is to reduce workload for bots.
Management of Media
Removable Media
For the proper management of removable media, the following steps will be taken, when applicable:
• A separate log or a clearly-defined section of the overall record shall be designated specifically for media
containing ePHI.
Contents of any reusable media being retired, replaced, will be made unrecoverable.
• All media will be stored and secured in accordance with manufacturers’ specifications.
• Cryptographic techniques should be used to protect data on removable media to maintain integrity and
confidentiality.
• Media degradation will be mitigated by transferring stored data to fresh media before becoming unreadable.
• Coincidental data damage or loss will be mitigated by making multiple copies of valuable data on separate
media.
• Removable media drives will only be enabled if there is a business reason for it.
• Transfer of information to removable media will be monitored.
Physical Media Transfer
N/A - [Organization] only uses Meta-data
Return of Assets Upon Termination
• The termination process includes the return of all previously issued physical and electronic assets owned by
or entrusted to [Organization], as outlined in the Employment Terms and Conditions, and Asset Management Policy.
• If [Organization] equipment was purchased by an employee or third party user, or personal equipment was used, all
relevant information is transferred to [Organization] and securely erased from the equipment.
• Unauthorized copying of information by employees and contractors will be monitored and controlled during
the termination period.
Disposal of Media
The steps for the secure disposal of media containing confidential information will be proportional to the sensitivity of
that information. The following guidelines will be applied accordingly:
• Identification of items that require disposal.
• Use of appropriate third party collection and disposal services in accordance with the Vendor Management
Policy.
• Secure disposal by incineration or shredding, or erasure of data for use by another application within the
company.
• Risk assessment of damaged media to determine disposal or repair.
• Whole-disk encryption to mitigate risk of disclosure of confidential information, in line with [Organization] Encryption Policy.
• Logging each disposal to maintain an audit trail.
Version Date Updates Actioned Reviewed
1.0 19.05.2023 Created CC TG
1.1 08.03.2024 Revised CC & EP TG
2.0 09.04.2024 Simple review EP EP
3.0 13.06.2025 Simple review EP TG
Policy version history
Policy details
Policy name
Asset Management Policy
Renewal date
June 12, 2026
Description
The Asset Management Policy defines the implementation and documentation of asset management practices, plans, processes &
procedures within the organization
