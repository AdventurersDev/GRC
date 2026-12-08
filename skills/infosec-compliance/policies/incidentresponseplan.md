# Incident Response Plan

> Policy template from the organization's Drata-generated policy set. Organization names, people, contacts and version history were removed and replaced with placeholders. Treat as a starting point: adapt scope, roles, tools and timelines, then approve and version it in the organization's own system.

- Category: Security
- Source label: incidentresponseplan-v3
- Library controls: INC-01, INC-02, INC-03, INC-04, INC-05, INC-06, INC-07
- SOC 2: CC2.3, CC4.2, CC7.3, CC7.4, CC7.5, CC9.1, P6.3, P6.6
- GDPR: Art. 32, Art. 33, Art. 34

---

Incident Response Plan
[Organization]
_________________________________________________________
Purpose
This security incident response policy is intended to establish controls to ensure detection of security vulnerabilities and
incidents, as well as quick reaction and response to security breaches. This document also provides implementing
instructions for security incident response, to include definitions, procedures, responsibilities, and performance
measures (metrics and reporting mechanisms).
Scope
This policy applies to all users of information systems within [Organization]. This typically includes employees and
contractors, as well as any external parties that come into contact with systems and information controlled by [Organization]
(hereinafter referred to as “users”). This policy must be made readily available to all users.
Background
A key objective of [Organization]’s Information Security Program is to focus on detecting information security weaknesses
and vulnerabilities so that incidents and breaches can be prevented wherever possible. [Organization] is committed to
protecting its employees, customers, and partners from illegal or damaging actions taken by others, either knowingly or
unknowingly. Despite this, incidents and data breaches are likely to happen; when they do, [Organization] is committed to
rapidly responding to them, which may include identifying, containing, investigating, resolving , and communicating
information related to the breach.
This policy requires that all users report any perceived or actual information security vulnerability or incident as soon
as possible using the contact mechanisms prescribed in this document. In addition, [Organization] must employ automated
scanning and reporting mechanisms that can be used to identify possible information security vulnerabilities and
incidents. If a vulnerability is identified, it must be resolved within a set period of time based on its severity. If an
incident is identified, it must be investigated within a set period of time based on its severity. If an incident is
confirmed as a breach, a set procedure must be followed to contain, investigate, resolve, and communicate information
to employees, customers, partners and other stakeholders.
Within this document, the following definitions apply:
• Information Security Vulnerability:
A vulnerability in an information system, information system security procedures, or administrative controls
that could be exploited to gain unauthorized access to information or to disrupt critical processing.
• Information Security Incident:
A suspected, attempted, successful, or imminent threat of unauthorized access, use, disclosure, breach,
modification, or destruction of information; interference with information technology operations; or
significant violation of information security policy.
• Information Security Event
An occurrence or change in the normal behavior of systems, networks or services that may impact security
and organizational operations (e.g., possible compromise of policies or failure of controls).
Roles and Responsibilities
[Organization] serves as primary contact, reviews and initiates incident response procedures per policy
Compliance / Privacy Officer (Operations manager)
Responsible for overseeing the incident response process and ensuring compliance with regulations as well as or
assessing the nature and scope of security incidents.
Coordinates all activities related to security incident identification, investigation, and notification. Determine the
appropriate response incidents.
Acts as the primary point of contact for incident-related inquiries from management, regulatory bodies, affected
individuals, and other stakeholders and ensures that breach notifications are sent to affected individuals, regulatory
agencies, and other relevant parties in a timely manner.
Security Officer (CTO)
Manages the technical aspects of security incident detection, analysis, and mitigation. Implements and maintains
security measures to prevent security incidents and to detect breaches promptly. Assists in the investigation of security
incidents to determine the extent of unauthorized access and potential data compromise.
IT Department (IT)
Supports the Security Officer in investigating security incidents. Implements technical controls to prevent future
incidents and enhance security posture. Participates in forensic analysis to determine the cause and extent of incidents
and assists in remediation efforts.
Policy
• All users must report any system vulnerability, incident, or event pointing to a possible incident to the
Security Officer as quickly as possible but no later than 2 business days.
• Incidents must be reported by creating a Jira ticket.
• Users must be trained on the procedures for reporting information security incidents or discovered
vulnerabilities, and their responsibilities to report such incidents. Failure to report information security
incidents shall be considered to be a security violation and will be reported to the Human Resources (HR)
Manager for disciplinary action.
• Information and artifacts associated with security incidents (including but not limited to files, logs, and screen
captures) must be preserved appropriately in the event that they need to be used as evidence of a crime.
• All information security incidents must be responded to through the incident management procedures defined
below.
Periodic Evaluation
It is important to note that the processes surrounding security incident response should be periodically reviewed and
evaluated for effectiveness. This also involves appropriate training of resources expected to respond to security
incidents, as well as the training of the general population regarding [Organization]'s expectation for them, relative to security
responsibilities. The incident response plan is tested annually.
Procedure For Establishing Incident Response System
• Define on-call schedules and assign an Information Security Manager (ISM) responsible for managing
incident response procedures during each availability window.
• Define a notification channel to alert the on-call ISM of a potential security incident. Establish a company
resource that includes up to date contact information for on-call ISM.
• Assign management sponsors from the Engineering, Legal, HR, Marketing, and C-Suite teams.
• Distribute Procedure For Executing Incident Response to all staff and ensure up-to-date versions are
accessible in a dedicated company resource.
• Require all staff to complete training for Procedure For Executing Incident Response at least once per year.
Reporting Incidents
The following situations are to be considered for information security event reporting:
• Ineffective security control;
• Breach of information integrity, confidentiality or availability expectations;
• Human errors;
• Non-compliances with policies or guidelines;
• Breaches of physical security arrangements;
• Uncontrolled system changes;
• Malfunctions of software or hardware;
• Access violations; and,
• Malfunctions or other anomalous system behavior indicative of a security attack or actual security breach.
Reporting Incidents - Cloud Service
(For Cloud Service Customers) [Organization] will acquire information from cloud service providers about the procedures for:
• Reporting a detected information security incident to the cloud service provider;
• Cloud service providers receiving reports concerning a detected information security incident;
• Monitoring the status of a reported information security incident.
Agreements between [Organization] and cloud service providers will outline the processes for responding to requests for
potential digital evidence or other information from within the cloud computing environment.
(For Cloud Service Providers) [Organization] will establish mechanisms for:
• Its cloud service customers to report an information security;
• [Organization] to report an information security incident to its cloud service customers;
• Its loud service customers to track the progress of a reported information security incident.
Agreements between [Organization] and its cloud service customers will outline the processes for responding to requests for
potential digital evidence or other information from within the cloud computing environment.
Procedure For Executing Incident Response
• When an information security incident is identified or detected, users must notify their immediate manager
within 2 business days. The manager must immediately notify the ISM on call for a proper response. The
following information must be included as part of the notification:
◦ Description of the incident
◦ Date, time, and location of the incident
◦ Person who discovered the incident
◦ How the incident was discovered
◦ Known evidence of the incident
◦ Affected system(s)
• Within 2 business days of the incident being reported, the ISM shall conduct a preliminary investigation and
risk assessment to review and confirm the details of the incident. If the incident is confirmed, the ISM must
assess the impact to [Organization] and assign a severity level, which will determine the level of remediation effort
required:
◦ High: the incident is potentially catastrophic to [Organization] and/or disrupts [Organization]’s day-to-day
operations; a violation of legal, regulatory or contractual requirements is likely.
◦ Medium: the incident will cause harm to one or more business units within [Organization] and/or will
cause delays to a business unit’s activities.
◦ Low: the incident is a clear violation of organizational security policy, but will not substantively
impact the business.
• The ISM, in consultation with management sponsors, shall determine appropriate incident response activities
in order to contain and resolve incidents.
• The ISM must take all necessary steps to preserve forensic evidence (e.g. log information, files, images) for
further investigation to determine if any malicious activity has taken place. The collection of evidence will be
managed by appropriate members with proper understanding and training in forensic evidence collection. In
the absence of such members, certified third-party professionals will be used. All such information must be
preserved and provided to law enforcement if the incident is determined to be malicious.
• If the incident is deemed as High or Medium, the ISM must work with the VP Brand/Creative, General
Counsel, and HR Manager to create and execute a communications plan that communicates the incident to
users, the public, and others affected.
• The ISM must take all necessary steps to resolve the incident and recover information systems, data, and
connectivity. All technical steps taken during an incident must be documented in [Organization]’s incident log, and
must contain the following:
◦ Description of the incident
◦ Incident severity level
◦ Root cause (e.g. source address, website malware, vulnerability)
◦ Evidence
◦ Mitigations applied (e.g. patch, re-image)
◦ Status (open, closed, archived)
◦ Disclosures (parties to which the details of this incident were disclosed to, such as customers,
vendors, law enforcement, etc.)
• After an incident has been resolved, the ISM must conduct a post-mortem that includes root cause analysis
and documentation of any lessons learned.
◦ In the event that the incident involves the breach of sensitive privacy data (e.g., PII), (1) an
assessment will also be conducted to determine the extent of harm, embarrassment, inconvenience,
or unfairness to affected parties; (2) all affected parties and appropriate organizations (e.g., Law
Enforcement) will be notified; and (3) every effort will be made to mitigate the harm to affected
parties.
• Depending on the severity of the incident, the Chief Executive Officer (CEO) may elect to contact external
authorities, including but not limited to law enforcement, private investigation firms, and government
organizations as part of the response to the incident.
• The ISM must notify all users of the incident, conduct additional training if necessary, and present any lessons
learned to prevent future occurrences. Where necessary, the HR Manager must take disciplinary action if a
user’s activity is deemed as malicious.
Public Cloud PII Protection
• [Organization] will conduct a review triggered by an information security incident, as part of its information security
incident management process.
• [Organization] could, depending on the circumstances, conduct a review triggered by an information security event,
where an actual, or the significant probability of, unauthorized access to PII or to any of [Organization]’s equipment
or facilities storing PII has not occurred. Such an event can include, without limitation, pings and other
broadcast attacks on firewalls or edge servers, port scans, unsuccessful log-on attempts, denial of service
attacks and packet sniffing.

APPENDIX A
Security Incident Report Template
1.0 Reported by
1.1 Last Name:
1.2 First Name:
1.3 Position:
1.4 Company/Org Name:
1.5 Telephone No:
1.6 E-mail:
2.0 Organization Details
2.1 Name of organization:
2.2 Type of organization:
2.3 Street Address:
2.4 At this time, is it known that other organizations are affected by this incident? (If so, list names, addresses,
telephone number, email addresses and contact persons):
3.0 Incident Details Including Injury and Impact Level
3.1 Date: 3.2
Time:
3.3 Location of affected site:
3.4 Brief summary of the incident (what has happened, where did it happen, when did it happen):
3.5 Description of the project/program and information involved, and, if applicable, the name of the specific
program:
3.6 Classification level of the information involved:
3.7 System compromise (detail):
3.8 Data compromise (detail):
3.9 Originator and /or Official Classification Authority of the information involved? (List name, address,
telephone no., email and contact person).
3.10 Is Foreign Government Information involved? Originating country or International organization?
3.0 Incident Details Including Injury and Impact Level
3.11 Did the incident occur on an accredited system authorized to process and store the information in
question?
3.12 Estimated injury level/sector:
3.13 Estimated impact level: (any compromise or disruption to service?)
3.14 Incident duration:
3.15 Estimated number of systems affected:
3.16 Percentage of organization systems affected:
3.17 Action taken:
3.18 Supporting documents attached (describe if any)
3.19 Multiple occurrence or first time this type of incident occurs within this location?
3.20 Incident Status (resolved or unresolved)
3.21 Has the matter been reported to other authorities? If so, list names, addresses, telephone no., email and
contact person.
4.0 Status of Mitigation Actions
4.1 Mitigation details to date: (List any actions that have been taken to mitigate incident and by whom)
4.2 Results of mitigation:
4.3 Additional assistance required?
5.0 Computer Network Defense Incident Type (if applicable)
5.1 Malicious code (Worm, virus, trojan, backdoor, rootkit, etc.):
5.2 Known vulnerability exploit (List the Common Vulnerabilities and Exposures (CVE) number
for known vulnerability):
5.3 Disruption of service:
5.4 Access violation (Unauthorized access attempt, successful unauthorized access, password
cracking, Etc.):
5.5 Accident or error (Equipment failure, operator error, user error, natural or accidental causes):
5.6 If the incident resulted from user error or malfeasance, reasons (training, disregard for policy,
5.0 Computer Network Defense Incident Type (if applicable)
other) and responsible parties:
5.7 Additional details:
5.8. Apparent Origin of Incident or Attack:
Source IP and
port:
URL:
Protocol:
Malware:
Additional
details:
6.0 Systems Affected
6.1 Network zone affected (Internet, administration, internal, etc.):
6.2 Type of system affected (File server, Web server, mail server, database, workstation (mobile or desktop),
etc.):
6.3 Operating system (specify version):
6.4 Protocols or services:
6.5 Application (specify version):
7.0 Post Incident Activities
7.1 Has information contained in this report been provided to the authorities? When?
7.2 Complete a root cause analysis to determine the reason for the incident and steps to prevent re-occurrence.
APPENDIX B
Breach Notification Procedures
GDPR and CCPA have additional requirements for incident response reporting. This APPENDIX will highlight those
requirements and the procedures that must be followed.
GDPR
Notification Timeline
In the case of a personal data breach:
• [Organization] will immediately, and not later than 72 hours after becoming aware of the breach, notify the
supervisory authority, [contact email] unless the personal data breach is unlikely to result in a risk to
the rights and freedoms of natural persons.
• If notification has to be submitted beyond the 72-hour deadline, [Organization] will include reasons for the delay
along with the notification.
• All processors must notify [Organization] of a breach without undue delay after becoming aware of the breach.
Notification to Supervisory Authority
The breach notification will, at the least::
• Describe the nature of the personal data breach including where possible, the categories and approximate
number of data subjects concerned and the categories and approximate number of personal data records
concerned;
• Communicate the name and contact details of [Organization]’s data protection officer or other contact point where
more information can be obtained;
• Describe the likely consequences of the personal data breach;
• Describe the measures taken or proposed to be taken to address the personal data breach, including, where
appropriate, measures to mitigate its possible adverse effects.
If all of the necessary information cannot be provided at the same time, [Organization] will provide the information in phases
without undue further delay.
All personal data breaches will be documented with the following:
• Facts relating to the personal data breach;
• Effects of the breach; and,
• Remedial action taken.
Notification to Data Subject
If a personal data breach is likely to result in a high risk to the rights and freedoms of natural persons, [Organization] will
immediately communicate the breach to the data subject. The notification will describe, in clear and plain language:
• Nature of the personal data breach;
• Name and contact details of the data protection officer or other contact point where more information can be
obtained;
• Description of the likely consequences of the personal data breach;
• Measures taken or proposed to be taken by the controller to address the personal data breach, including, where
appropriate, measures to mitigate its possible adverse effects.
Data subject notification will not be required if:
• [Organization] has appropriate technical and organizational protection measures, and those measures are applied to
the personal data affected by the personal data breach, in particular those that render the personal data
unintelligible to any person who is not authorized to access it, such as encryption;
• [Organization] has taken subsequent measures which ensure that the high risk to the rights and freedoms of data
subjects is no longer likely to materialize;
• It would involve disproportionate effort on the part of [Organization]. In such a case, the communication could be a
public communication or similar measure whereby the data subjects are informed in an equally effective
manner.
CCPA
Notification Timeline
In the event of a breach that compromises personal information:
• [Organization] will notify affected CA residents as expediently as possible and without unreasonable delay, while
taking into account legitimate needs to cooperate with law enforcement and any measures necessary to
determine the scope of the breach and restore the reasonable integrity of the data system
• [Organization] may delay notification if law enforcement determines that notification will impede a criminal
investigation
• All third-party entities that maintain personal information on behalf of [Organization] are required to inform [Organization]
of any security breach immediately, if the personal information was, or is reasonably believed to have been,
acquired by an unauthorized person.
Notification Guidelines
The notice will include the following minimum information:
• Name and contact information of the one issuing the notice
• List of the types of personal information involved in the breach
• Key dates involving the breach
• Whether a delay in providing the notice is attributable to an investigation by law enforcement
• A general description of the breach
• The contact information of major credit reporting agencies, if the breach exposed a social security number or
a driver’s license or CA identification card number
[Organization] will ensure that all information on notices follow these guidelines:
• Written in plain language
• Titled “Notice of Data Breach”
• Organized under the following headings:
◦ What Happened?
◦ What Information Was Involved?
◦ What We Are Doing?
◦ What You Can Do
◦ For More Information
• Title and headings will be clearly and conspicuously displayed
• Font size will be no smaller than 10-point type
If a single breach requires notification to more than 500 California residents, [Organization] will also submit a sample copy of
the notification to California’s Attorney General.
Notification Delivery
Notification may be sent:
• In writing
• Electronically, provided it satisfies the provisions regarding electronic records and signatures set for in the
federal E-Sign Act, 15 U.S.C.§ 7001 et seq.
• Via substitute notice if the cost of providing notice is greater than $250,000, the number of persons to be
notified exceeds $500,000, or the business does not have sufficient contact information. The substitute notice
must include all of the following:
◦ An email notice (when the business has an email address for the affected individuals)
◦ Conspicuous posting of the notice on the business’s website (if the business has one) for at least 30
days
◦ Notification to major statewide media
Sample Breach Notification Letter
[Date]
[Name of Affected Individual]
[Individual’s Address]
[City, State, ZIP]
NOTICE OF DATA BREACH
Dear [Affected Individual Name],
We are sending this letter to you as part of our continuing commitment to your privacy, and to inform you of a recent
data breach at [Organization]. Although we are unaware of any actual misuse of your information, we are providing notice to
you and other potentially affected individuals about the incident, and outlining some steps you may take to help protect
yourself.
WHAT HAPPENED
On [Date of Discovery] we became aware that your private information may have been compromised. We believe the
breach occurred on or about <Date the breach actually occurred> and involved <Description of what happened,
such as theft, loss of files in transit, hacker attack. AVOID A STATEMENT OF BLAME>.
WHAT INFORMATION WAS INVOLVED
The private information that may have been compromised includes:
• <Insert what type of information was breached, such as name, address, social security number, medical
information>
WHAT WE ARE DOING
We have taken a number of steps to investigate this breach and prevent any potential harm to you, including but not
limited to:
• <Insert what you did or are doing to investigate the breach and mitigate harm, including reporting to
law enforcement, if applicable>
• <Provide information about what steps the business has taken or will take to protect affected
individuals from future data breaches>
WHAT YOU CAN DO
To protect yourself from harm, you may take additional steps, including: <you may choose to add/substitute others,
including offering a free year of credit monitoring if the breach is significant>
• Registering a fraud alert with a credit bureau such as the ones listed here, and ordering your credit reports:
◦ Experian: www.experian.com
◦ TransUnion: www.transunion.com
◦ Equifax: www.equifax.com
• Monitor your bank and credit card statements
<OPTIONAL> NEXT STEP
As an added precaution,
• <Provide advice on steps impacted persons can take to protect themselves>
FOR MORE INFORMATION
We understand that this may pose an inconvenience to you. We sincerely apologize and regret that this situation has
occurred. [Organization] is committed to protecting your personal information, and we want to assure you that we have
policies and procedures to protect your privacy.
If you have any questions, or if there is anything that we can do to assist you, please contact us at [phone] ,
CET during office hours
Policy version history
Policy details
Policy name
Incident Response Plan
Renewal date
June 12, 2026
Description
The Incident Response Plan is intended to establish controls to ensure detection of security vulnerabilities and incidents, as well as quick
reaction and response to security breaches.
