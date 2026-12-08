<!-- Rendered from the JSON file of the same name next to this file. Keep both in sync; tests/run_tests.py checks that they agree. -->
# SOC 2 Trust Services Criteria — full catalog
Edition: 2017 TSC with revised points of focus (2022). Status as of 2026-12-07. 61 criteria: 33 common criteria (Security), 3 Availability, 2 Confidentiality, 5 Processing Integrity, 18 Privacy.
Requirement and point-of-focus text below is **paraphrased**, not AICPA wording. Points of focus guide evaluation; they are not mandatory checklists. Library controls are from [control-library.md](control-library.md); Drata DCF codes are the mappings in the Drata SOC 2 framework.

## CC1 Control environment (Security (common criteria))

### CC1.1 — Integrity and ethical values

The entity shows a commitment to integrity and ethical values.

**Points of focus (paraphrased):** Tone at the top set by board and management; Standards of conduct defined and communicated; Adherence to standards evaluated; Deviations addressed in a timely way; Third-party service providers held to the standards.

**Typical evidence:** Code of conduct and acknowledgments; Background check records; Whistleblower/ethics channel; Disciplinary records for deviations.

**Library controls:** GOV-01 Information security and privacy policy set, GOV-02 Code of conduct, HR-01 Background screening, HR-02 Employment and contractor terms, HR-05 Performance evaluations, COM-03 Internal communication and whistleblowing channels

**Drata DCF:** DCF-40, DCF-9, DCF-32, DCF-38, DCF-39

### CC1.2 — Board independence and oversight

The board (or equivalent governing body) is independent of management and oversees the design and operation of internal control.

**Points of focus (paraphrased):** Oversight responsibilities defined; Relevant expertise on the board; Independence from management; Oversight of security, availability and other in-scope commitments; Supplements with external expertise where needed.

**Typical evidence:** Board or governing body charter; Minutes showing security/risk reporting; Board composition and independence notes.

**Library controls:** GOV-03 Governing body oversight, GOV-04 Organizational structure, roles and responsibilities, ISMS-04 Management review

**Drata DCF:** DCF-19, DCF-41, DCF-42, DCF-144, DCF-146

### CC1.3 — Structures, reporting lines and responsibilities

Management, with board oversight, sets structures, reporting lines and appropriate authorities and responsibilities to pursue objectives.

**Points of focus (paraphrased):** Considers all structures of the entity; Reporting lines established; Authorities and responsibilities defined and limited; Roles for third parties defined; Structures reviewed periodically.

**Typical evidence:** Org chart; Role descriptions incl. security and privacy roles; RACI or ownership register; Employment/contractor terms.

**Library controls:** GOV-03 Governing body oversight, GOV-04 Organizational structure, roles and responsibilities, GOV-09 Privacy program scope and accountability, HR-02 Employment and contractor terms, PRV-13 Data protection officer, PRV-14 EU/EEA representative

**Drata DCF:** DCF-14, DCF-42, DCF-144, DCF-173

### CC1.4 — Competence

The entity demonstrates a commitment to attract, develop and retain competent individuals in line with objectives.

**Points of focus (paraphrased):** Competence policies and practices set; Competence evaluated and shortfalls addressed; Talent attracted, developed and retained; Succession planned; Training to maintain technical competence.

**Typical evidence:** Job descriptions with required skills; Hiring/screening records; Security awareness and role training completion; Performance reviews.

**Library controls:** GOV-02 Code of conduct, HR-01 Background screening, HR-02 Employment and contractor terms, HR-03 Security awareness training, HR-04 Data protection training, HR-05 Performance evaluations, CHG-08 Secure development training and standards, AI-03 AI literacy programme

**Drata DCF:** DCF-40, DCF-36, DCF-38, DCF-44, DCF-46

### CC1.5 — Accountability

The entity holds individuals accountable for their internal control responsibilities.

**Points of focus (paraphrased):** Accountability enforced through structures and authorities; Performance measures and incentives set; Pressures considered; Performance evaluated and rewards/discipline applied.

**Typical evidence:** Performance evaluations; Disciplinary policy and cases; Signed responsibilities/acknowledgments.

**Library controls:** GOV-02 Code of conduct, GOV-04 Organizational structure, roles and responsibilities, HR-05 Performance evaluations, HR-06 Disciplinary process, COM-03 Internal communication and whistleblowing channels

**Drata DCF:** DCF-9, DCF-14, DCF-38, DCF-44, DCF-570

## CC2 Information and communication (Security (common criteria))

### CC2.1 — Quality information

The entity obtains or generates and uses relevant, quality information to support the functioning of internal control.

**Points of focus (paraphrased):** Information requirements identified; Internal and external data captured; Data processed into reliable information; Quality maintained through processing; Information assets inventoried and documented.

**Typical evidence:** Asset and data inventories; Architecture and data-flow diagrams; System description; Policy set with version control.

**Library controls:** GOV-01 Information security and privacy policy set, GOV-05 Compliance obligations and objectives register, ISMS-05 Control of documented information, COM-05 Architecture, network and data-flow diagrams, AST-01 Asset inventory, AST-02 Data classification, PRV-01 Records of processing activities (RoPA), AI-01 AI system inventory and role classification

**Drata DCF:** DCF-13, DCF-20, DCF-21, DCF-22, DCF-33

### CC2.2 — Internal communication

The entity communicates information internally, including objectives and responsibilities for internal control, needed to support internal control.

**Points of focus (paraphrased):** Internal control information communicated; Communication with the board; Separate channels for reporting (e.g. whistleblowing); Responsibilities communicated to personnel; Security and privacy obligations communicated.

**Typical evidence:** Policy publication and acknowledgments; Security training content and completion; Internal channels and announcements; Incident reporting instructions.

**Library controls:** GOV-01 Information security and privacy policy set, GOV-04 Organizational structure, roles and responsibilities, HR-03 Security awareness training, HR-04 Data protection training, COM-03 Internal communication and whistleblowing channels, AI-03 AI literacy programme

**Drata DCF:** DCF-9, DCF-14, DCF-32, DCF-33, DCF-36

### CC2.3 — External communication

The entity communicates with external parties about matters affecting the functioning of internal control.

**Points of focus (paraphrased):** Communication with external parties about commitments; Inbound channels from customers and others; Communication with the board about external findings; Separate channels for external reporting; System boundaries and changes communicated to users.

**Typical evidence:** Terms of service, MSA, SLA; Security/trust page or documentation; Customer change notifications; External vulnerability/incident reporting channel.

**Library controls:** GOV-10 Contact with authorities and special interest groups, GOV-11 Intellectual property and records protection, COM-01 Customer commitments and system description, COM-02 External reporting channel, COM-04 Customer change notifications, INC-06 Notification of individuals and customers, INC-08 Third-party breach reporting instructions, VND-03 Annual vendor compliance review, VND-04 Vendor agreements, VND-06 Sub-processor register and change notice, CNF-02 Confidentiality agreements, PRV-03 Privacy notices, PRV-17 Processor obligations, PRV-18 Joint controller arrangements, PRV-19 Supervisory authority cooperation, AI-04 AI transparency notices and content marking

**Drata DCF:** DCF-8, DCF-56, DCF-57, DCF-63, DCF-64

## CC3 Risk assessment (Security (common criteria))

### CC3.1 — Objectives specified

The entity specifies objectives clearly enough to identify and assess risks relating to them.

**Points of focus (paraphrased):** Operational, reporting and compliance objectives set; Objectives reflect commitments and system requirements; Risk tolerances considered; Objectives reviewed.

**Typical evidence:** Documented security/availability/confidentiality objectives; Customer commitments; Risk methodology referencing objectives.

**Library controls:** GOV-05 Compliance obligations and objectives register, ISMS-03 Security objectives and performance measurement, RSK-01 Risk assessment, RSK-02 Risk treatment plan, COM-01 Customer commitments and system description

**Drata DCF:** DCF-15, DCF-16, DCF-17, DCF-19, DCF-64

### CC3.2 — Risk identification and analysis

The entity identifies risks to its objectives across the entity and analyzes them to decide how they should be managed.

**Points of focus (paraphrased):** Entity, subsidiary, division and function levels covered; Internal and external factors analyzed; Appropriate management involved; Significance of risks estimated; Response determined; Threats and vulnerabilities to system components identified; Vendor and business-partner risks considered.

**Typical evidence:** Risk assessment report and register; Threat and vulnerability inputs; Risk treatment decisions.

**Library controls:** GOV-06 Policy exception management, RSK-01 Risk assessment, RSK-02 Risk treatment plan, RSK-05 Threat intelligence, VUL-01 Vulnerability scanning, VUL-02 Penetration testing, VND-02 Vendor due diligence, VND-04 Vendor agreements, PRV-10 DPIA procedure, AI-01 AI system inventory and role classification, AI-02 Risk classification and prohibited-practice screening, AI-05 AI risk management and data governance, AI-10 Fundamental rights impact assessment

**Drata DCF:** DCF-15, DCF-16, DCF-17, DCF-18, DCF-56

### CC3.3 — Fraud risk

The entity considers the potential for fraud when assessing risks.

**Points of focus (paraphrased):** Types of fraud considered; Incentives and pressures assessed; Opportunities assessed (including unauthorized access and data alteration); Attitudes and rationalizations assessed; Threats from use of technology considered.

**Typical evidence:** Fraud risk assessment section or document; Related control mappings.

**Library controls:** GOV-07 Control monitoring and internal evaluation, RSK-01 Risk assessment, RSK-02 Risk treatment plan, RSK-03 Fraud risk assessment

**Drata DCF:** DCF-15, DCF-16, DCF-17, DCF-160, DCF-778

### CC3.4 — Change impact

The entity identifies and assesses changes that could significantly affect the system of internal control.

**Points of focus (paraphrased):** External environment changes assessed; Business model changes assessed; Leadership changes assessed; Changes in vendor and business-partner relationships assessed; Technology changes assessed.

**Typical evidence:** Risk reassessment triggered by significant change; Change impact records; Management meeting minutes.

**Library controls:** RSK-01 Risk assessment, RSK-02 Risk treatment plan, RSK-04 Significant change assessment, VND-04 Vendor agreements, PRV-10 DPIA procedure

**Drata DCF:** DCF-15, DCF-16, DCF-17, DCF-19, DCF-56

## CC4 Monitoring activities (Security (common criteria))

### CC4.1 — Ongoing and separate evaluations

The entity selects, develops and performs ongoing and/or separate evaluations to confirm that internal control components are present and functioning.

**Points of focus (paraphrased):** Mix of ongoing and separate evaluations; Rate of change considered; Baseline understanding established; Knowledgeable personnel perform evaluations; Business processes integrated; Scope and frequency adjusted to risk; Objective evaluations (e.g. internal audit, pen tests).

**Typical evidence:** Continuous control monitoring results with run history; Internal audit or self-assessment reports; Penetration test reports; Access review records.

**Library controls:** GOV-07 Control monitoring and internal evaluation, ISMS-03 Security objectives and performance measurement, ISMS-06 Internal audit programme, RSK-01 Risk assessment, ACC-07 Periodic user access reviews, VUL-01 Vulnerability scanning, VUL-02 Penetration testing, OPS-05 Protection during audit testing, VND-03 Annual vendor compliance review, PRV-24 Privacy program monitoring, PRV-25 Security of processing assessment

**Drata DCF:** DCF-11, DCF-15, DCF-18, DCF-19, DCF-56

### CC4.2 — Deficiency communication

The entity evaluates internal control deficiencies and communicates them in a timely way to those responsible for corrective action, including senior management and the board as appropriate.

**Points of focus (paraphrased):** Results assessed; Deficiencies communicated to responsible parties and to management/board; Corrective actions monitored.

**Typical evidence:** Deficiency/finding tracker; Remediation tickets with closure; Management or board reporting.

**Library controls:** GOV-03 Governing body oversight, GOV-08 Deficiency and finding management, ISMS-04 Management review, RSK-01 Risk assessment, RSK-02 Risk treatment plan, VUL-02 Penetration testing, VUL-03 Vulnerability remediation SLAs, INC-04 Post-incident review

**Drata DCF:** DCF-15, DCF-16, DCF-17, DCF-19, DCF-56

## CC5 Control activities (Security (common criteria))

### CC5.1 — Control selection

The entity selects and develops control activities that help mitigate risks to acceptable levels.

**Points of focus (paraphrased):** Integrated with risk assessment; Entity-specific factors considered; Relevant business processes covered; Mix of control types; Different levels of the entity; Segregation of duties addressed.

**Typical evidence:** Risk-to-control mapping; Control matrix; Segregation-of-duties design.

**Library controls:** RSK-01 Risk assessment, RSK-02 Risk treatment plan, ACC-05 Access provisioning with approval, ACC-09 Role-based access and segregation of duties, CHG-03 Peer review and approval before merge, CHG-05 Restricted deployment to production, PRV-25 Security of processing assessment, AI-07 Human oversight

**Drata DCF:** DCF-15, DCF-16, DCF-17, DCF-19, DCF-69

### CC5.2 — Technology general controls

The entity selects and develops general control activities over technology to support achievement of objectives.

**Points of focus (paraphrased):** Dependency between business processes and technology general controls determined; Technology infrastructure controls; Security management process controls; Technology acquisition, development and maintenance controls.

**Typical evidence:** IT general controls matrix; Vulnerability management and hardening standards; SDLC controls.

**Library controls:** GOV-01 Information security and privacy policy set, RSK-01 Risk assessment, RSK-02 Risk treatment plan, ACC-01 Access control policy, VUL-01 Vulnerability scanning, VUL-02 Penetration testing, CHG-01 SDLC and change management policy, CHG-10 Security requirements and secure architecture

**Drata DCF:** DCF-16, DCF-17, DCF-18, DCF-19, DCF-32

### CC5.3 — Policies and procedures

The entity deploys control activities through policies that set expectations and procedures that put policies into action.

**Points of focus (paraphrased):** Policies and procedures established; Responsibility and accountability assigned; Performed in a timely manner; Corrective action taken; Competent personnel perform them; Policies reassessed periodically.

**Typical evidence:** Approved policy set and procedures; Policy owners and review dates; Policy exception records.

**Library controls:** GOV-01 Information security and privacy policy set, GOV-04 Organizational structure, roles and responsibilities, GOV-06 Policy exception management, ISMS-05 Control of documented information, RSK-01 Risk assessment, ACC-01 Access control policy, OPS-01 Documented operating procedures, CHG-01 SDLC and change management policy, BCP-01 Business continuity and disaster recovery plan, BCP-02 BC/DR testing, AI-06 AI technical documentation, QMS and conformity

**Drata DCF:** DCF-13, DCF-15, DCF-25, DCF-26, DCF-32

## CC6 Logical and physical access (Security (common criteria))

### CC6.1 — Logical access security architecture

The entity implements logical access security software, infrastructure and architectures over protected information assets to protect them from security events.

**Points of focus (paraphrased):** Information assets identified and inventoried; Logical access restricted; Users identified and authenticated; Network segmentation considered; Points of access managed; Access to data, software and functions restricted; Credentials and keys managed; Encryption used to protect data; Cryptographic keys protected; Access to data and system components reviewed.

**Typical evidence:** Asset inventory; Identity provider/SSO/MFA configuration; Network and security-group configuration; Encryption and key management configuration; Hardening baselines.

**Library controls:** HR-08 Remote working, AST-01 Asset inventory, AST-02 Data classification, AST-04 Mobile device management, END-01 Endpoint disk encryption, END-04 Screen lock, END-05 Password manager, ACC-01 Access control policy, ACC-02 Unique user IDs, ACC-03 Multi-factor authentication, ACC-04 Authentication standards and session management, ACC-07 Periodic user access reviews, ACC-08 Privileged access management, ACC-09 Role-based access and segregation of duties, ACC-10 Secrets and service account management, ACC-11 Restricted and logged access to production and customer data, NET-01 Network security controls, NET-02 Network segmentation and environment separation, NET-03 Secure remote access, CRY-01 Encryption at rest, CRY-02 Encryption in transit, CRY-03 Cryptographic key management, CFG-01 Hardening and configuration baselines, OPS-03 Software installation and privileged utilities, CHG-05 Restricted deployment to production, CHG-09 Source code access restriction, CNF-01 Customer data segregation

**Drata DCF:** DCF-55, DCF-71, DCF-12, DCF-20, DCF-49

### CC6.2 — User registration and removal

Before issuing credentials and granting access, the entity registers and authorizes new users; it removes credentials when access is no longer authorized.

**Points of focus (paraphrased):** Access request authorized before credentials issued; Credentials removed when no longer authorized; Credentials reviewed periodically.

**Typical evidence:** Joiner tickets with approval; Leaver tickets reconciled to HR terminations with timeliness; User access review records.

**Library controls:** HR-07 Offboarding, ACC-01 Access control policy, ACC-02 Unique user IDs, ACC-05 Access provisioning with approval, ACC-06 Timely access removal, ACC-07 Periodic user access reviews

**Drata DCF:** DCF-71, DCF-10, DCF-11, DCF-43, DCF-69

### CC6.3 — Role-based access, least privilege and segregation of duties

The entity authorizes, modifies or removes access to data, software, functions and other protected assets based on roles, responsibilities or system design, considering least privilege and segregation of duties.

**Points of focus (paraphrased):** Access creation and modification authorized; Access removed on role change or termination; Role-based access control used; Access reviewed periodically.

**Typical evidence:** Role definitions and permission matrices; Mover tickets; Privileged access lists and reviews; Access review evidence with resulting changes.

**Library controls:** HR-07 Offboarding, ACC-01 Access control policy, ACC-02 Unique user IDs, ACC-05 Access provisioning with approval, ACC-06 Timely access removal, ACC-07 Periodic user access reviews, ACC-08 Privileged access management, ACC-09 Role-based access and segregation of duties, ACC-11 Restricted and logged access to production and customer data

**Drata DCF:** DCF-71, DCF-10, DCF-11, DCF-43, DCF-69

### CC6.4 — Physical access

The entity restricts physical access to facilities and protected information assets (such as data centers, backup media and other sensitive locations) to authorized personnel.

**Points of focus (paraphrased):** Physical access created, modified and removed with authorization; Physical access reviewed periodically; Physical access recovered on termination.

**Typical evidence:** Office badge system records and reviews; Visitor logs; Cloud/data center provider SOC report (subservice); Device management for physical assets.

**Library controls:** HR-07 Offboarding, AST-04 Mobile device management, ACC-07 Periodic user access reviews, PHY-01 Office physical access, PHY-02 Data center controls via subservice provider, PHY-03 Clear desk and clear screen, PHY-04 Equipment and facility protection, VND-03 Annual vendor compliance review, VND-04 Vendor agreements

**Drata DCF:** DCF-11, DCF-43, DCF-56, DCF-57, DCF-574

### CC6.5 — Asset disposal

The entity removes protections over physical assets only after the ability to read or recover data and software from them has been diminished and is no longer needed.

**Points of focus (paraphrased):** Data and software identified for disposal; Data removed or destroyed before disposal; Disposal confirmed.

**Typical evidence:** Media sanitization and destruction certificates; Device wipe records (MDM); Disposal procedure.

**Library controls:** HR-07 Offboarding, AST-03 Secure disposal of media and devices, AST-04 Mobile device management

**Drata DCF:** DCF-43, DCF-107, DCF-109, DCF-123, DCF-574

### CC6.6 — Protection against external threats

The entity implements logical access security measures to protect against threats from sources outside its system boundaries.

**Points of focus (paraphrased):** Access restricted at boundary points; Identification and authentication of external users; Credentials protected during transmission (e.g. encryption, MFA); Boundary protection systems (firewalls, WAF, IDS); Remote access secured.

**Typical evidence:** Firewall/security-group rules and reviews; MFA enforcement; WAF/DDoS configuration; VPN/ZTNA configuration; Session timeout settings.

**Library controls:** HR-08 Remote working, END-04 Screen lock, ACC-03 Multi-factor authentication, ACC-04 Authentication standards and session management, NET-01 Network security controls, NET-02 Network segmentation and environment separation, NET-03 Secure remote access, NET-04 WAF and DDoS protection, CRY-01 Encryption at rest, CRY-02 Encryption in transit

**Drata DCF:** DCF-48, DCF-55, DCF-54, DCF-62, DCF-67

### CC6.7 — Restricting transmission and movement of information

The entity restricts the transmission, movement and removal of information to authorized internal and external users and processes, and protects it during transmission, movement or removal.

**Points of focus (paraphrased):** Data transmission restricted; Encryption used in transit; Removable media protected; Mobile devices protected.

**Typical evidence:** TLS configuration evidence; Endpoint disk encryption reports; DLP or removable-media controls; MDM compliance reports.

**Library controls:** AST-02 Data classification, AST-04 Mobile device management, END-01 Endpoint disk encryption, END-03 Automatic security updates, AST-05 Labelling and information transfer, CRY-02 Encryption in transit, CNF-01 Customer data segregation, CNF-05 Data loss prevention

**Drata DCF:** DCF-51, DCF-55, DCF-45, DCF-52, DCF-61

### CC6.8 — Malicious and unauthorized software

The entity implements controls to prevent or detect, and act upon, the introduction of unauthorized or malicious software.

**Points of focus (paraphrased):** Application and software installation restricted; Unauthorized changes to software detected; Defined configuration standards; Anti-malware deployed and updated; Software scanned before implementation.

**Typical evidence:** EDR/anti-malware coverage report; Software allow-listing or install restrictions; File integrity monitoring or detection alerts.

**Library controls:** AST-04 Mobile device management, END-02 Anti-malware / EDR, END-03 Automatic security updates, NET-05 Intrusion and threat detection, OPS-03 Software installation and privileged utilities, OPS-04 Web filtering

**Drata DCF:** DCF-50, DCF-87, DCF-152, DCF-293, DCF-294

## CC7 System operations (Security (common criteria))

### CC7.1 — Configuration and vulnerability detection

To meet its objectives, the entity uses detection and monitoring procedures to identify configuration changes that introduce new vulnerabilities and susceptibilities to newly discovered vulnerabilities.

**Points of focus (paraphrased):** Configuration standards defined and monitored; Infrastructure and software monitored for noncompliance; Changes that introduce vulnerabilities detected; Unknown or unauthorized components detected; Vulnerability scans conducted.

**Typical evidence:** Vulnerability scan results and remediation tickets; Configuration monitoring (CSPM) results; Penetration test findings and fixes; Patch status.

**Library controls:** RSK-05 Threat intelligence, END-02 Anti-malware / EDR, END-03 Automatic security updates, NET-05 Intrusion and threat detection, CFG-01 Hardening and configuration baselines, VUL-01 Vulnerability scanning, VUL-02 Penetration testing, VUL-03 Vulnerability remediation SLAs, VUL-04 Code and dependency scanning

**Drata DCF:** DCF-51, DCF-18, DCF-19, DCF-50, DCF-87

### CC7.2 — Anomaly monitoring

The entity monitors system components and their operation for anomalies indicating malicious acts, natural disasters and errors, and analyzes anomalies to decide whether they are security events.

**Points of focus (paraphrased):** Detection policies and procedures; Detection measures designed and deployed; Filters to analyze anomalies; Detection tools monitored for effectiveness.

**Typical evidence:** Logging and monitoring policy; SIEM/log platform configuration and retention; Alert rules and alert populations; IDS/WAF alerts.

**Library controls:** END-02 Anti-malware / EDR, ACC-11 Restricted and logged access to production and customer data, NET-04 WAF and DDoS protection, NET-05 Intrusion and threat detection, LOG-01 Logging and monitoring policy, LOG-02 Centralised security logging, LOG-03 Alerting and event triage, OPS-02 Clock synchronisation, AI-08 AI logging and monitoring

**Drata DCF:** DCF-79, DCF-87, DCF-88, DCF-91, DCF-741

### CC7.3 — Security event evaluation

The entity evaluates security events to determine whether they could or did cause a failure to meet objectives (security incidents) and, if so, acts to prevent or address such failures.

**Points of focus (paraphrased):** Responsibility to evaluate events assigned; Incident response procedures in place; Events evaluated and escalated; Root cause of incidents determined; Personal information breaches identified (if in scope).

**Typical evidence:** Security event/ticket population with triage; Incident classification records; Escalation evidence.

**Library controls:** COM-02 External reporting channel, LOG-03 Alerting and event triage, INC-01 Incident response plan and team, INC-02 Security event tracking, INC-03 Incident response testing, INC-04 Post-incident review, INC-05 Personal data breach assessment and authority notification, INC-06 Notification of individuals and customers, INC-07 Breach register, AI-09 Post-market monitoring and serious incident reporting

**Drata DCF:** DCF-28, DCF-29, DCF-30, DCF-135, DCF-154

### CC7.4 — Incident response

The entity responds to identified security incidents by running a defined incident response program to understand, contain, remediate and communicate them.

**Points of focus (paraphrased):** Roles and responsibilities assigned; Incidents contained; Threats mitigated; Affected parties communicated with; Incident response plan evaluated and tested periodically.

**Typical evidence:** Incident response plan; Incident records with timeline, containment and communication; Tabletop or IR test records.

**Library controls:** OPS-01 Documented operating procedures, INC-01 Incident response plan and team, INC-02 Security event tracking, INC-03 Incident response testing, INC-04 Post-incident review, INC-05 Personal data breach assessment and authority notification, INC-06 Notification of individuals and customers, AI-09 Post-market monitoring and serious incident reporting

**Drata DCF:** DCF-28, DCF-29, DCF-30, DCF-135, DCF-154

### CC7.5 — Incident recovery

The entity identifies, develops and implements activities to recover from identified security incidents.

**Points of focus (paraphrased):** Affected environment restored; Root cause communicated; Changes implemented to prevent recurrence; Lessons learned identified; Recovery plan tested.

**Typical evidence:** Post-incident reviews and lessons learned; Corrective action tickets; Recovery evidence.

**Library controls:** INC-01 Incident response plan and team, INC-02 Security event tracking, INC-03 Incident response testing, INC-04 Post-incident review, INC-06 Notification of individuals and customers, BCP-02 BC/DR testing

**Drata DCF:** DCF-28, DCF-29, DCF-30, DCF-135, DCF-154

## CC8 Change management (Security (common criteria))

### CC8.1 — Change management

The entity authorizes, designs, develops or acquires, configures, documents, tests, approves and implements changes to infrastructure, data, software and procedures to meet its objectives.

**Points of focus (paraphrased):** Changes managed through the system lifecycle; Changes authorized, designed, documented and tracked; Baseline configuration maintained; Changes tested and approved; Emergency changes handled; Segregation between development and production; Confidentiality and privacy considered in design; Patches managed.

**Typical evidence:** Change population from version control/CI; Pull-request approvals and branch protection; Test results in pipeline; Deployment logs and deployer identity; Emergency change records.

**Library controls:** NET-02 Network segmentation and environment separation, CFG-01 Hardening and configuration baselines, VUL-04 Code and dependency scanning, CHG-01 SDLC and change management policy, CHG-02 Version control, CHG-03 Peer review and approval before merge, CHG-04 Automated testing before deployment, CHG-05 Restricted deployment to production, CHG-06 Emergency change process, CHG-07 Separate environments and test data, CHG-08 Secure development training and standards, CHG-09 Source code access restriction, CHG-10 Security requirements and secure architecture, CHG-11 Outsourced development oversight, PRV-11 Privacy by design and default review, AI-06 AI technical documentation, QMS and conformity

**Drata DCF:** DCF-4, DCF-5, DCF-31, DCF-76, DCF-104

## CC9 Risk mitigation (Security (common criteria))

### CC9.1 — Business disruption risk

The entity identifies, selects and develops risk mitigation activities for risks arising from potential business disruptions.

**Points of focus (paraphrased):** Risk mitigation activities considered for business disruption; Insurance considered to offset financial impact.

**Typical evidence:** Business continuity and disaster recovery plan; BC/DR test results; Cyber insurance policy.

**Library controls:** RSK-01 Risk assessment, RSK-02 Risk treatment plan, RSK-06 Cyber insurance, INC-01 Incident response plan and team, BCP-01 Business continuity and disaster recovery plan, BCP-02 BC/DR testing, BCP-03 Backups

**Drata DCF:** DCF-15, DCF-25, DCF-26, DCF-157, DCF-159

### CC9.2 — Vendor and business-partner risk

The entity assesses and manages risks associated with vendors and business partners.

**Points of focus (paraphrased):** Requirements for vendor relationships established; Vendor risks assessed and periodically reviewed; Vendor performance and compliance monitored; Vendor relationships terminated when needed; Vendor confidentiality and privacy commitments obtained; Vendor controls (e.g. SOC reports) reviewed.

**Typical evidence:** Vendor management policy and inventory with risk tiers; Due diligence records; Annual review of vendor SOC/ISO reports and CUECs; Vendor contracts and DPAs.

**Library controls:** INC-08 Third-party breach reporting instructions, CHG-11 Outsourced development oversight, PHY-02 Data center controls via subservice provider, VND-01 Vendor management policy and inventory, VND-02 Vendor due diligence, VND-03 Annual vendor compliance review, VND-04 Vendor agreements, VND-05 Data processing agreements, VND-06 Sub-processor register and change notice, VND-07 Vendor offboarding, HIP-03 Business associate agreements, PRV-15 International transfer mechanisms, AI-11 AI value-chain and GPAI obligations

**Drata DCF:** DCF-56, DCF-57, DCF-168, DCF-507, DCF-537

## A1 Availability (Availability)

### A1.1 — Capacity management

The entity maintains, monitors and evaluates current processing capacity and use of system components to manage demand and enable additional capacity to meet objectives.

**Points of focus (paraphrased):** Current usage measured; Capacity forecasted; Changes made based on forecasts.

**Typical evidence:** Capacity and performance dashboards with thresholds; Autoscaling/load-balancer configuration; Capacity review records.

**Library controls:** BCP-06 Capacity and performance monitoring, BCP-07 Redundancy and load balancing

**Drata DCF:** DCF-96

### A1.2 — Environmental protections, backup and recovery infrastructure

The entity authorizes, designs, develops or acquires, implements, operates, approves, maintains and monitors environmental protections, software, data backup processes and recovery infrastructure to meet objectives.

**Points of focus (paraphrased):** Environmental threats identified; Environmental protections designed and monitored; Backup processes implemented and monitored; Recovery infrastructure in place (e.g. redundant regions).

**Typical evidence:** Backup configuration and job population with failure follow-up; Redundancy/multi-AZ architecture; Cloud provider SOC report for environmental controls; DR plan.

**Library controls:** RSK-01 Risk assessment, BCP-01 Business continuity and disaster recovery plan, BCP-02 BC/DR testing, BCP-03 Backups, BCP-04 Backup monitoring, BCP-07 Redundancy and load balancing, PHY-02 Data center controls via subservice provider, PHY-04 Equipment and facility protection

**Drata DCF:** DCF-16, DCF-25, DCF-26, DCF-77, DCF-99

### A1.3 — Recovery testing

The entity tests recovery plan procedures that support system recovery to meet its objectives.

**Points of focus (paraphrased):** Recovery plan implemented; Recovery plan tested periodically; Test results evaluated and plans updated; Integrity and completeness of backup data tested.

**Typical evidence:** DR/BCP test reports; Backup restore test records; Plan updates after tests.

**Library controls:** BCP-01 Business continuity and disaster recovery plan, BCP-02 BC/DR testing, BCP-05 Backup restore testing

**Drata DCF:** DCF-25, DCF-26, DCF-100

## C1 Confidentiality (Confidentiality)

### C1.1 — Identify and maintain confidential information

The entity identifies and maintains confidential information to meet its confidentiality objectives.

**Points of focus (paraphrased):** Confidential information identified; Confidential information protected from destruction and unauthorized access; Confidentiality commitments in contracts.

**Typical evidence:** Data classification policy; Confidential data inventory; Encryption and access restrictions on confidential stores; Tenant segregation design; NDAs.

**Library controls:** GOV-11 Intellectual property and records protection, HR-02 Employment and contractor terms, AST-02 Data classification, AST-05 Labelling and information transfer, ACC-09 Role-based access and segregation of duties, ACC-11 Restricted and logged access to production and customer data, CRY-01 Encryption at rest, CRY-02 Encryption in transit, CHG-07 Separate environments and test data, CNF-01 Customer data segregation, CNF-02 Confidentiality agreements, CNF-05 Data loss prevention, PRV-21 Pseudonymisation and anonymisation standard

**Drata DCF:** DCF-55, DCF-45, DCF-54, DCF-59, DCF-61

### C1.2 — Dispose of confidential information

The entity disposes of confidential information to meet its confidentiality objectives.

**Points of focus (paraphrased):** Confidential information identified for destruction; Confidential information destroyed per retention and commitments.

**Typical evidence:** Retention schedule; Customer data deletion on termination records; Secure disposal records.

**Library controls:** HR-07 Offboarding, AST-03 Secure disposal of media and devices, VND-07 Vendor offboarding, CNF-03 Retention schedule and enforced deletion, CNF-04 Customer data deletion on termination

**Drata DCF:** DCF-43, DCF-103, DCF-107, DCF-109, DCF-123

## PI1 Processing integrity (Processing integrity)

### PI1.1 — Processing specifications

The entity obtains or generates, uses and communicates relevant, quality information about processing objectives, including definitions of data processed and product and service specifications.

**Points of focus (paraphrased):** Functional and nonfunctional requirements defined; Data definitions documented; Specifications communicated to users.

**Typical evidence:** Product/data specifications; API documentation; Customer-facing processing descriptions.

**Library controls:** PIN-01 Processing specifications

### PI1.2 — Input controls

The entity implements policies and procedures over system inputs, including controls over completeness and accuracy, to meet processing integrity objectives.

**Points of focus (paraphrased):** Input requirements defined; Input completeness and accuracy checked; Input errors identified and corrected.

**Typical evidence:** Input validation rules; Rejected-input logs and resolution.

**Library controls:** PIN-02 Input validation, AI-05 AI risk management and data governance

### PI1.3 — Processing controls

The entity implements policies and procedures over system processing so that products, services and reporting meet specifications.

**Points of focus (paraphrased):** Processing specifications defined; Processing activities monitored; Errors detected and corrected; Processing recorded.

**Typical evidence:** Job monitoring and error queues; Reconciliations; Automated tests.

**Library controls:** CHG-04 Automated testing before deployment, PIN-03 Processing monitoring and error handling, AI-08 AI logging and monitoring

### PI1.4 — Output controls

The entity implements policies and procedures so that system output is complete, accurate, timely and delivered only to intended recipients, in line with specifications.

**Points of focus (paraphrased):** Output protected; Output distributed only to intended parties; Output completeness and accuracy reviewed.

**Typical evidence:** Output reconciliation; Delivery logs; Recipient access controls.

**Library controls:** PIN-04 Output controls

### PI1.5 — Storage controls

The entity implements policies and procedures to store inputs, items in processing and outputs completely, accurately and on time, in line with specifications.

**Points of focus (paraphrased):** Stored items protected from theft, corruption and destruction; Archived and backup data protected; Records of system activity retained.

**Typical evidence:** Data integrity checks; Versioning/immutability settings; Retention configuration.

**Library controls:** PIN-05 Storage integrity

## P1 Notice (Privacy)

### P1.1 — Privacy notice

The entity gives data subjects notice about its privacy practices, kept current and delivered in a timely way.

**Points of focus (paraphrased):** Notice communicated at or before collection; Changes communicated; Notice clear and conspicuous; Purpose, choice, collection, use, retention, access, disclosure and quality covered.

**Typical evidence:** Privacy notice versions with dates; Notice placement at collection points.

**Library controls:** PRV-03 Privacy notices, HIP-02 Notice of Privacy Practices, AI-12 Affected-person information and explanation

## P2 Choice and consent (Privacy)

### P2.1 — Choice and consent

The entity communicates the choices available about collection, use, retention, disclosure and disposal of personal information, obtains consent where needed, and documents it.

**Points of focus (paraphrased):** Choices communicated; Consequences of refusal communicated; Consent obtained before processing where required; Consent documented; Explicit consent for sensitive information.

**Typical evidence:** Consent records and logs; Preference center/cookie banner configuration; Withdrawal handling records.

**Library controls:** PRV-04 Consent management, PRV-05 Cookie and tracker consent, PRV-09 Objection, marketing opt-out and automated decision safeguards, CCP-01 Opt-out of sale/sharing and limit use of sensitive PI

## P3 Collection (Privacy)

### P3.1 — Collection limited to objectives

Personal information is collected consistent with the entity's privacy objectives.

**Points of focus (paraphrased):** Collection limited to stated purposes; Fair and lawful collection; Third-party sources reviewed.

**Typical evidence:** Data inventory vs. stated purposes; Lawful-basis/purpose register; Form field reviews.

**Library controls:** PRV-01 Records of processing activities (RoPA), PRV-02 Lawful basis register, PRV-12 Purpose limitation and minimisation review

### P3.2 — Explicit consent for collection

Where explicit consent is required, the entity communicates the need, the consequences of refusal, and obtains and documents consent before collecting.

**Points of focus (paraphrased):** Need for explicit consent communicated; Consent obtained and documented before collection.

**Typical evidence:** Explicit consent flows and records.

**Library controls:** PRV-04 Consent management

## P4 Use, retention and disposal (Privacy)

### P4.1 — Use limitation

The entity limits use of personal information to the purposes identified in its objectives.

**Points of focus (paraphrased):** Uses limited to stated purposes; New purposes assessed before use.

**Typical evidence:** Purpose register; Annual purpose review; Access controls on personal data.

**Library controls:** PRV-12 Purpose limitation and minimisation review, HIP-01 HIPAA permitted uses and disclosures

### P4.2 — Retention

The entity retains personal information consistent with its objectives.

**Points of focus (paraphrased):** Retention periods defined; Information protected while retained.

**Typical evidence:** Retention schedule; Automated retention configuration.

**Library controls:** CNF-03 Retention schedule and enforced deletion

### P4.3 — Secure disposal

The entity securely disposes of personal information consistent with its objectives.

**Points of focus (paraphrased):** Information captured for disposal; Disposed of securely; Requests for deletion handled.

**Typical evidence:** Deletion job logs; Erasure request records; Disposal certificates.

**Library controls:** AST-03 Secure disposal of media and devices, CNF-03 Retention schedule and enforced deletion, CNF-04 Customer data deletion on termination, PRV-08 Rectification, erasure and restriction handling

## P5 Access (Privacy)

### P5.1 — Data subject access

The entity grants identified and authenticated data subjects the ability to access their stored personal information for review and, on request, provides physical or electronic copies.

**Points of focus (paraphrased):** Identity authenticated; Access provided in an understandable form; Denials explained.

**Typical evidence:** DSAR log with response dates; Identity verification records; Sample responses.

**Library controls:** PRV-06 Data subject request procedure, PRV-07 Access and portability fulfilment, HIP-01 HIPAA permitted uses and disclosures

### P5.2 — Correction

The entity corrects, amends or appends personal information based on information from data subjects, and communicates changes to third parties as committed or required.

**Points of focus (paraphrased):** Corrections made; Denials explained; Corrections passed to third parties.

**Typical evidence:** Rectification request records; Downstream notification records.

**Library controls:** PRV-06 Data subject request procedure, PRV-08 Rectification, erasure and restriction handling

## P6 Disclosure and notification (Privacy)

### P6.1 — Disclosure with consent

The entity discloses personal information to third parties with the data subject's explicit consent where required, and consent is obtained before disclosure.

**Points of focus (paraphrased):** Disclosures communicated; Consent obtained where required; Disclosure only for identified purposes.

**Typical evidence:** Third-party/recipient register; Consent records for disclosures.

**Library controls:** VND-06 Sub-processor register and change notice, PRV-15 International transfer mechanisms, PRV-23 Recipient and disclosure register, HIP-01 HIPAA permitted uses and disclosures

### P6.2 — Record of authorized disclosures

The entity creates and keeps a complete, accurate and timely record of authorized disclosures of personal information.

**Points of focus (paraphrased):** Disclosures recorded; Records retained.

**Typical evidence:** Disclosure log; Law-enforcement request register.

**Library controls:** PRV-16 Government and law-enforcement request handling, PRV-23 Recipient and disclosure register

### P6.3 — Record of unauthorized disclosures

The entity creates and keeps a complete, accurate and timely record of detected or reported unauthorized disclosures, including breaches.

**Points of focus (paraphrased):** Unauthorized disclosures recorded; Records retained.

**Typical evidence:** Breach/incident register incl. non-notified breaches.

**Library controls:** INC-07 Breach register

### P6.4 — Third-party privacy commitments

The entity obtains privacy commitments from vendors and other third parties who have access to personal information and assesses their compliance periodically.

**Points of focus (paraphrased):** Commitments obtained; Compliance assessed; Corrective action taken.

**Typical evidence:** DPAs and privacy terms; Vendor privacy reviews.

**Library controls:** VND-04 Vendor agreements, VND-05 Data processing agreements, HIP-03 Business associate agreements, PRV-17 Processor obligations

### P6.5 — Third-party breach notification commitments

The entity obtains commitments from vendors and other third parties with access to personal information to notify it of actual or suspected unauthorized disclosures, and acts on those notifications.

**Points of focus (paraphrased):** Notification commitments obtained; Notifications handled.

**Typical evidence:** Contract breach-notice clauses; Vendor incident notifications and handling.

**Library controls:** INC-08 Third-party breach reporting instructions, VND-04 Vendor agreements, HIP-03 Business associate agreements

### P6.6 — Breach notification

The entity notifies affected data subjects, regulators and others of breaches and incidents as required to meet its objectives.

**Points of focus (paraphrased):** Notification procedures in place; Notifications made within required timeframes.

**Typical evidence:** Notification decision log; Copies of notices with dates.

**Library controls:** INC-05 Personal data breach assessment and authority notification, INC-06 Notification of individuals and customers

### P6.7 — Accounting of information and disclosures

On request, the entity provides data subjects an accounting of the personal information it holds and its disclosures.

**Points of focus (paraphrased):** Accounting provided on request; Identity authenticated.

**Typical evidence:** Access responses listing recipients; Disclosure records.

**Library controls:** PRV-07 Access and portability fulfilment, PRV-23 Recipient and disclosure register, HIP-01 HIPAA permitted uses and disclosures

## P7 Quality (Privacy)

### P7.1 — Data quality

The entity collects and maintains accurate, up-to-date, complete and relevant personal information.

**Points of focus (paraphrased):** Accuracy and completeness maintained; Relevance assessed.

**Typical evidence:** Self-service update features; Data quality checks.

**Library controls:** PRV-20 Data accuracy

## P8 Monitoring and enforcement (Privacy)

### P8.1 — Inquiries, complaints and compliance monitoring

The entity has a process to receive, address, resolve and communicate privacy inquiries, complaints and disputes, and monitors compliance with its privacy commitments, correcting deficiencies.

**Points of focus (paraphrased):** Complaints and inquiries handled; Resolution communicated; Compliance reviewed periodically; Deficiencies corrected.

**Typical evidence:** Privacy inquiry/complaint log; Privacy program review or audit; Corrective actions.

**Library controls:** GOV-09 Privacy program scope and accountability, COM-02 External reporting channel, PRV-06 Data subject request procedure, PRV-19 Supervisory authority cooperation, PRV-22 Privacy inquiries and complaints, PRV-24 Privacy program monitoring
