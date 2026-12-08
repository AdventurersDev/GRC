# Business Continuity Plan

> Policy template from the organization's Drata-generated policy set. Organization names, people, contacts and version history were removed and replaced with placeholders. Treat as a starting point: adapt scope, roles, tools and timelines, then approve and version it in the organization's own system.

- Category: Continuity
- Source label: businesscontinuityplan-v5
- Library controls: BCP-01, BCP-02
- SOC 2: A1.2, A1.3, CC5.3, CC7.5, CC9.1
- GDPR: Art. 32

---

Business Continuity Plan
[Organization] ([Organization])
_________________________________________________
Purpose
This policy establishes procedures to recover [Organization] following a disruption in conjunction with the Disaster Recovery
Plan.
Policy
[Organization] policy requires that:
• A plan and process for business continuity, including the backup and recovery of systems and data, must be
defined and documented.
• The Business Continuity Plan shall be simulated and tested at least once a year. Metrics shall be measured and
identified recovery enhancements shall be filed to improve the process.
• Security controls and requirements must be maintained during all Business Continuity Plan activities.
Roles and Responsibilities
This Policy is maintained by the [Organization] Security Officer and Privacy Officer. All executive leadership shall be
informed of any and all contingency events.
Line of Succession
The following order of succession ensures that decision-making authority for the [Organization] Business Continuity Plan is
uninterrupted. The CEO is responsible for ensuring the safety of personnel and the execution of procedures
documented within this Plan. The Head of Engineering is responsible for the recovery of [Organization] technical
environments. If the CEO or Head of Engineering is unable to function as the overall authority or chooses to delegate
this responsibility to a successor, the Business Operations Lead shall function as that authority or choose an alternative
delegate.
Response Teams and Responsibilities
The following teams have been developed and trained to respond to a contingency event affecting [Organization]
infrastructure and systems.
• HR & Facilities is responsible for ensuring the physical safety of all [Organization] personnel and environmental
safety at each [Organization] physical location. The team members also include site leads at each [Organization] work site.
The team leader is the Head of HR who reports to the CEO.
• DevOps is responsible for assuring all applications, web services, platforms, and their supporting
infrastructure in the Cloud. The team is also responsible for testing re-deployments and assessing damage to
the environment. The team leader is the Head of Engineering.
• Security is responsible for assessing and responding to all cybersecurity related incidents according to [Organization] Incident Response policy and procedures. The security team shall assist the above teams in recovery as
needed in non-cybersecurity events. The team leader is the Security Officer.
Members of the above teams must maintain local copies of the contact information of the Business Continuity Plan
succession team. Additionally, the team leads must maintain a local copy of this policy in the event Internet access is
not available during a disaster scenario.
Policy
Business Impact Analysis (BIA)
The BIA will help identify and prioritize system components by correlating them to the business processes that the
system supports. It will allow for the characterization of the impact on the processes if the system becomes
unavailable. The BIA has three steps:
• Determine business processes and recovery criticality. Business processes supported by the system are
identified and the impact of a system disruption to those processes is determined along with outage impacts
and estimated downtime. The downtime should reflect the maximum that an organization can tolerate while
still maintaining the mission.
• Identify resource requirements. Realistic recovery efforts require a thorough evaluation of the resources
required to resume mission/business processes and related interdependencies as quickly as possible. Examples
of resources that should be identified include facilities, personnel, equipment, software, data files, system
components, and vital records.
• Identify recovery priorities for system resources. Based upon the results from the previous activities,
system resources can more clearly be linked to critical mission/business processes. Priority levels can be
established for sequencing recovery activities and resources.
• See Appendix A for the BIA breakdown.
Work Site Recovery
[Organization] is a virtual organization, where most of the employees work from home. In the event an [Organization] facility is not
functioning due to a disaster, employees will simply work from home or locate to a secondary site with Internet access,
until the physical recovery of the facility impacted is complete.
[Organization]’s software development organization has the ability to work from any location with Internet access and does
not require an office-provided Internet connection.
Application Service Event Recovery
[Organization] software is installed on-prem within the client's environment, so its service is not reliant on anything within [Organization]. An event that may cause service interruption / downtime must therefore either be a software problem that needs
to be fixed or a problem within the client's work space. How the response is handled, depends on the severity of the
problem and which support package the customer has paid for - in accordance with the EULA.
APPENDIX A
Business Impact Analysis
I. System Description
[Organization] integrates with a typical RPA production environment. The [Organization] WebServer is hosted on its own virtual
machine. This will give the best network access segregation by letting you separate the server from the RPA
environment and more safely expose [Organization] to the rest of the organization.
The alternative is a minimal installation.
Our tests have proven the direct database connection mode to perform best, so this is the recommended setup.
The Platform sits on top of current RPA technology stack (on-premise or cloud) and makes the control room superfluent.
Based on the different business process requirements, primarily SLAs (Service Level Agreements) each automated
process has with the organization, the platform will prioritize work based on time to deadline, bot availability, the current
state of digital workers, and the amount of work.
The on-premise agent is dependent on resources at the customer site for availability and recovery. [Organization] supports the
recovery process as required.
The cloud agent has some dependencies on the cloud provider. Recovery procedures include internal and 3rd party
procedures and resources..
II. Data Collection
The data used in the orchestration is production data i.e. meta data, like number of sessions, number of items in a queue
etc.
STEP 1. Determine Process and System Criticality
A stop in a process can depend on many things. It can be a customer internal infrastructure error, a bug in the system or
an outside event - like a power outage.
Before contacting [Organization], the client should identify the specific business processes that depend on or support the
information system, using input from users, managers, business process owners, and other internal or external points of
contact.
In the event of a critical internal error at [Organization], the following business processes are considered the most critical. In
the processes described below, we are looking at our own business processes.
Outage Impacts
Below are the impact categories and levels of severity to the company that would result for that particular impact
category, if the business process could not be performed.
These impact categories are the most critical for the organization.
BUSINESS PROCESS DESCRIPTION
Software Development Process
The development of our software is critical
for development, deployment of new
features, bug fiixes or hot fixes. Our
software will not stop working even if our
software development process is affected
Testing/Implementation/Deployment Process Customer implementations - considered
critical, but see comments above
Ticketing and Support Process
Customer support - if zendesk goes down it
is critical, but we can always use phones to
give support
HR Processes On/off boarding, benefits.
Accounting Processes AP/AR, Payroll...
Legal Processes Legal processes
BUSINESS PROCESS
IMPACT CATEGORY
Financial Operational Reputation Regulatory IMPACT
Software Development Process Low Med Low Low
Estimated Downtime
Downtime factors resulting from a disruptive event will has been estimated by working directly with business process
owners, departmental staff, managers, and other stakeholders. The following downtime categories have been
considered:
• Maximum Tolerable Downtime (MTD). The MTD represents the total amount of time managers are willing
to accept for a business process outage or disruption and includes all impact considerations. Determining
MTD is important because it could leave continuity planners with imprecise direction on:
◦ Selection of an appropriate recovery method; and
◦ The depth of detail which will be required when developing recovery procedures, including their
scope and content.
• Recovery Time Objective (RTO). RTO defines the maximum amount of time that a system resource can
remain unavailable before there is an unacceptable impact on other system resources, supported business
processes, and the MTD. Determining the information system resource RTO is important for selecting
appropriate technologies that are best suited for meeting the MTD.
• Recovery Point Objective (RPO). The RPO represents the point in time, prior to a disruption or system
outage, to which business process data must be recovered (given the most recent backup copy of the data)
after an outage.
STEP 2. Identify Resource Requirements
Identify the resources in support of business processes, including hardware, software, and other resources such as data
files.
Testing/Implementation/Deployment Process Low Med Med Low
Ticketing and Support Process Low Med Med Low
HR Processes Med Med Low Med
Accounting Processes Med Low Low Med
Legal Processes Med Low Med Med
BUSINESS PROCESS MTD RTO RPO
Software Development Process 5 3 1
Testing/Implementation/Deployment Process 5 3 2
Ticketing and Support Process 1 2 hr 1
HR Processes 5 3 2
Accounting Processes 5 3 2
Legal Processes 3 1 1
SYSTEM RESOURCE/COMPONENT PLATFORM/OS/VERSION (AS
APPLICABLE)
DESCRIPTION
1Password Autmatically upadated - always latest version pw manager
Microsoft Autmatically upadated - always latest version office apps
STEP 3. Identify Recovery Priorities for System Resources
The order of recovery for resources, are as follows including the time for recovering the resource following a “worst
case” (complete rebuild/repair or replacement) disruption.
Any alternate strategies in place to meet expected RTOs will be identified, including backup or spare equipment and
vendor support contracts
SYSTEM RESOURCE/COMPONENT PLATFORM/OS/VERSION (AS
APPLICABLE)
DESCRIPTION
Jira Autmatically upadated - always latest
version ticketing
[HR system] Autmatically upadated - always latest
version HR
GITHUB Autmatically upadated - always latest version Dev
PRIORITY SYSTEM RESOURCE/COMPONENT RTO
1 1Password 2 hrs
2 Microsoft 4 hrs
3 Jira 4 hrs
4 GitHub 2 days
5 Bamboo 2 days
Policy version history
Policy details
Policy name
Business Continuity Plan
Renewal date
June 12, 2026
Description
A business continuity plan (BCP) is a document that outlines how a business will continue operating during an unplanned disruption in
service.
