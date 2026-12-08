<!-- Rendered from the JSON file of the same name next to this file. Keep both in sync; tests/run_tests.py checks that they agree. -->
# GDPR — full article catalog
Regulation (EU) 2016/679, all 99 articles. Status as of 2026-12-07 (Digital Omnibus amendments are proposals, not law). Summaries are paraphrases; the JSON carries the official text for the articles in the Drata GDPR catalog. Each article is typed: **obligation** articles must map to at least one control.

## Chapter I — General provisions

### Art. 1 — Subject-matter and objectives

Type: scope · Applies to: n/a

Sets the regulation's purpose: protecting individuals' fundamental rights in personal-data processing and the free movement of personal data in the EU.

### Art. 2 — Material scope

Type: scope · Applies to: n/a

Covers wholly or partly automated processing, and manual processing in filing systems; excludes purely personal/household activity, law-enforcement processing under Directive 2016/680, and activities outside EU law.

**Key points:** Household exemption is narrow; EU institutions covered by Regulation 2018/1725 instead.

### Art. 3 — Territorial scope

Type: scope · Applies to: n/a

Applies to processing in the context of an EU/EEA establishment wherever processing happens, and to non-EU controllers/processors offering goods or services to, or monitoring behaviour of, people in the EU.

**Key points:** Targeting test: language, currency, delivery, marketing to EU; Monitoring includes tracking and profiling online; Triggers Art. 27 representative duty.

### Art. 4 — Definitions

Type: scope · Applies to: n/a

Defines personal data, processing, controller, processor, consent, personal data breach, pseudonymisation, profiling, special categories-related terms, main establishment and others.

**Key points:** Personal data includes identifiable via indirect identifiers; Pseudonymised data remains personal data.

## Chapter II — Principles

### Art. 5 — Principles relating to processing of personal data

Type: obligation · Applies to: controller

Personal data must be processed lawfully, fairly and transparently; for specified purposes; minimised; accurate; kept no longer than necessary; and secured. The controller must be able to demonstrate compliance (accountability).

**Key points:** Six principles in 5(1)(a)-(f); Accountability in 5(2).

**Typical evidence:** Privacy policies; RoPA; Retention schedule; Minimisation reviews.

**Library controls:** GOV-01 Information security and privacy policy set, GOV-05 Compliance obligations and objectives register, GOV-09 Privacy program scope and accountability, GOV-11 Intellectual property and records protection, ISMS-05 Control of documented information, HR-04 Data protection training, AST-02 Data classification, AST-03 Secure disposal of media and devices, CHG-07 Separate environments and test data, CNF-03 Retention schedule and enforced deletion, PIN-02 Input validation, PRV-02 Lawful basis register, PRV-03 Privacy notices, PRV-12 Purpose limitation and minimisation review, PRV-20 Data accuracy, AI-05 AI risk management and data governance

**Drata DCF:** DCF-32, DCF-45, DCF-117, DCF-121, DCF-526

### Art. 6 — Lawfulness of processing

Type: obligation · Applies to: controller

Processing needs one of six lawful bases: consent, contract, legal obligation, vital interests, public task, or legitimate interests (balanced against the individual's rights).

**Key points:** Basis set per purpose before processing; Legitimate interests needs a documented balancing test (LIA); Compatibility test for further processing (6(4)).

**Typical evidence:** Lawful-basis register; LIAs.

**Library controls:** PRV-01 Records of processing activities (RoPA), PRV-02 Lawful basis register, PRV-04 Consent management

**Drata DCF:** DCF-536

### Art. 7 — Conditions for consent

Type: obligation · Applies to: controller

Where consent is relied on, the controller must be able to show it was given; requests must be distinguishable, clear and plain; consent can be withdrawn as easily as given; consent must be freely given.

**Key points:** Proof of consent; Withdrawal as easy as giving; No bundling with service where not necessary.

**Typical evidence:** Consent logs; Consent UI versions.

**Library controls:** PRV-03 Privacy notices, PRV-04 Consent management, PRV-05 Cookie and tracker consent

**Drata DCF:** DCF-115, DCF-529, DCF-530

### Art. 8 — Conditions applicable to child's consent in relation to information society services

Type: obligation · Applies to: controller

For online services offered directly to children relying on consent, a child below 16 (member states may lower to 13) needs parental authorisation; the controller makes reasonable efforts to verify it.

**Key points:** Age threshold varies by member state (13-16); Reasonable verification effort.

**Typical evidence:** Age-gating design; Parental consent records.

**Library controls:** PRV-04 Consent management

**Drata DCF:** DCF-115, DCF-529, DCF-530

### Art. 9 — Processing of special categories of personal data

Type: obligation · Applies to: controller

Processing health, genetic, biometric (for ID), racial/ethnic, political, religious, union membership, sex life/orientation data is prohibited unless an Art. 9(2) condition applies.

**Key points:** Need both an Art. 6 basis and an Art. 9(2) condition; National law may add conditions (9(4)).

**Typical evidence:** Special-category register; Condition documentation; DPIA where large scale.

**Library controls:** AST-02 Data classification, PRV-01 Records of processing activities (RoPA), PRV-02 Lawful basis register, PRV-04 Consent management

**Drata DCF:** DCF-536

### Art. 10 — Processing of personal data relating to criminal convictions and offences

Type: obligation · Applies to: controller

Criminal-offence data may only be processed under official authority or where EU/member-state law authorises it with safeguards.

**Key points:** Background checks often rely on national law.

**Typical evidence:** Legal authorisation reference; Access restrictions.

**Library controls:** PRV-01 Records of processing activities (RoPA), PRV-02 Lawful basis register

**Drata DCF:** DCF-536

### Art. 11 — Processing which does not require identification

Type: obligation · Applies to: controller

A controller need not hold extra data just to identify someone for GDPR purposes; if it cannot identify the person it informs them where possible, and rights 15-20 apply only if the person provides identifying information.

**Key points:** Supports minimisation and pseudonymised designs.

**Typical evidence:** DSAR procedure handling of unidentifiable data.

**Library controls:** PRV-03 Privacy notices, PRV-06 Data subject request procedure, PRV-12 Purpose limitation and minimisation review, PRV-21 Pseudonymisation and anonymisation standard

**Drata DCF:** DCF-121, DCF-534, DCF-541

## Chapter III — Rights of the data subject

### Art. 12 — Transparent information, communication and modalities for the exercise of the rights of the data subject

Type: obligation · Applies to: controller

Information and communications must be concise, intelligible and easily accessible; the controller facilitates rights and responds within one month of receipt, extendable by two further months for complex or numerous requests, with notice of the extension within the first month; free of charge unless manifestly unfounded or excessive; may request identity confirmation where in reasonable doubt.

**Key points:** One month to respond; up to +2 months with reasons; Inform of refusal and right to complain; Identity verification proportionate (12(6)).

**Typical evidence:** DSAR log with timestamps; Response templates.

**Library controls:** PRV-03 Privacy notices, PRV-06 Data subject request procedure, PRV-22 Privacy inquiries and complaints

**Drata DCF:** DCF-534, DCF-540, DCF-541

### Art. 13 — Information to be provided where personal data are collected from the data subject

Type: obligation · Applies to: controller

At collection, tell the person who the controller is, DPO contact, purposes and lawful basis, legitimate interests pursued, recipients, transfers and safeguards, retention, their rights, the right to withdraw consent and complain, whether provision is required, and any automated decision-making.

**Key points:** Provide at the time of collection; Update when purposes change.

**Typical evidence:** Privacy notices with versions; Collection-point screenshots.

**Library controls:** PRV-03 Privacy notices, AI-04 AI transparency notices and content marking, AI-12 Affected-person information and explanation

**Drata DCF:** DCF-534

### Art. 14 — Information to be provided where personal data have not been obtained from the data subject

Type: obligation · Applies to: controller

When data comes from elsewhere, provide the Art. 13 information plus categories and source, within a reasonable period (at most one month), at first communication, or before first disclosure; limited exceptions such as disproportionate effort.

**Key points:** Deadline: within one month at latest; Exceptions must be documented.

**Typical evidence:** Notice for indirectly collected data; Exception assessments.

**Library controls:** PRV-03 Privacy notices, AI-04 AI transparency notices and content marking

**Drata DCF:** DCF-534

### Art. 15 — Right of access by the data subject

Type: obligation · Applies to: controller

Individuals may get confirmation of processing, a copy of their data and information about purposes, categories, recipients, retention, rights, source, and automated decision-making; copies must not adversely affect others' rights.

**Key points:** First copy free; Include recipients and transfers safeguards.

**Typical evidence:** Access response packages; Redaction records.

**Library controls:** PRV-06 Data subject request procedure, PRV-07 Access and portability fulfilment, PRV-23 Recipient and disclosure register, AI-12 Affected-person information and explanation

**Drata DCF:** DCF-540, DCF-541

### Art. 16 — Right to rectification

Type: obligation · Applies to: controller

Individuals may have inaccurate data corrected and incomplete data completed without undue delay.

**Typical evidence:** Rectification records.

**Library controls:** PRV-06 Data subject request procedure, PRV-08 Rectification, erasure and restriction handling, PRV-20 Data accuracy

**Drata DCF:** DCF-540, DCF-541

### Art. 17 — Right to erasure ('right to be forgotten')

Type: obligation · Applies to: controller

Individuals may have data erased without undue delay on specified grounds (no longer necessary, consent withdrawn, objection, unlawful processing, legal obligation, child's data); controllers that made data public take reasonable steps to inform others; exceptions apply (e.g. legal claims, legal obligation).

**Key points:** Erasure across systems incl. backups policy; Exceptions documented.

**Typical evidence:** Erasure request records; Deletion job logs.

**Library controls:** CNF-03 Retention schedule and enforced deletion, CNF-04 Customer data deletion on termination, PRV-06 Data subject request procedure, PRV-08 Rectification, erasure and restriction handling

**Drata DCF:** DCF-540, DCF-541

### Art. 18 — Right to restriction of processing

Type: obligation · Applies to: controller

Individuals may have processing restricted while accuracy or objections are checked, where processing is unlawful but erasure is opposed, or where data is needed for legal claims; restricted data is only stored, with limited exceptions.

**Typical evidence:** Restriction flags in systems; Request records.

**Library controls:** PRV-06 Data subject request procedure, PRV-08 Rectification, erasure and restriction handling

**Drata DCF:** DCF-540, DCF-541

### Art. 19 — Notification obligation regarding rectification or erasure of personal data or restriction of processing

Type: obligation · Applies to: controller

The controller tells each recipient of the data about any rectification, erasure or restriction unless impossible or disproportionate, and tells the individual who the recipients are on request.

**Typical evidence:** Recipient register; Downstream notification records.

**Library controls:** PRV-06 Data subject request procedure, PRV-08 Rectification, erasure and restriction handling, PRV-23 Recipient and disclosure register

**Drata DCF:** DCF-531, DCF-540, DCF-541

### Art. 20 — Right to data portability

Type: obligation · Applies to: controller

For data provided by the individual and processed by automated means on consent or contract, the individual can receive it in a structured, commonly used, machine-readable format and have it transmitted to another controller where technically feasible.

**Typical evidence:** Export feature/format; Portability request records.

**Library controls:** PRV-06 Data subject request procedure, PRV-07 Access and portability fulfilment

**Drata DCF:** DCF-540, DCF-541

### Art. 21 — Right to object

Type: obligation · Applies to: controller

Individuals may object to processing based on public task or legitimate interests (controller must stop unless compelling grounds), and absolutely to direct marketing; the right must be explicitly brought to their attention at first communication.

**Key points:** Direct marketing objection is absolute; Must be presented separately and clearly.

**Typical evidence:** Opt-out/suppression lists; Objection records.

**Library controls:** PRV-03 Privacy notices, PRV-06 Data subject request procedure, PRV-09 Objection, marketing opt-out and automated decision safeguards, CCP-01 Opt-out of sale/sharing and limit use of sensitive PI

**Drata DCF:** DCF-540, DCF-541

### Art. 22 — Automated individual decision-making, including profiling

Type: obligation · Applies to: controller

Individuals have the right not to be subject to solely automated decisions with legal or similarly significant effects, unless necessary for a contract, authorised by law, or based on explicit consent, with safeguards including human intervention and the right to contest.

**Key points:** Special-category data only with 9(2)(a) or (g) and safeguards; Overlaps with EU AI Act deployer duties.

**Typical evidence:** ADM inventory; Human review procedure.

**Library controls:** PRV-06 Data subject request procedure, PRV-09 Objection, marketing opt-out and automated decision safeguards, AI-07 Human oversight, AI-12 Affected-person information and explanation

**Drata DCF:** DCF-540, DCF-541

### Art. 23 — Restrictions

Type: member-state · Applies to: n/a

EU or member-state law may restrict rights and certain obligations for listed public-interest objectives, with required safeguards.

**Key points:** Check national law before relying on a restriction.

## Chapter IV — Controller and processor

### Art. 24 — Responsibility of the controller

Type: obligation · Applies to: controller

The controller implements appropriate, risk-based technical and organisational measures to ensure and demonstrate compliance, reviews and updates them, and applies data protection policies where proportionate.

**Key points:** Demonstrability; Periodic review.

**Typical evidence:** Privacy program documentation; Policy set; Program reviews.

**Library controls:** GOV-01 Information security and privacy policy set, GOV-03 Governing body oversight, GOV-04 Organizational structure, roles and responsibilities, GOV-05 Compliance obligations and objectives register, GOV-06 Policy exception management, GOV-07 Control monitoring and internal evaluation, GOV-08 Deficiency and finding management, GOV-09 Privacy program scope and accountability, ISMS-04 Management review, ISMS-05 Control of documented information, ISMS-06 Internal audit programme, HR-04 Data protection training, RSK-01 Risk assessment, RSK-02 Risk treatment plan, RSK-04 Significant change assessment, PRV-03 Privacy notices, PRV-12 Purpose limitation and minimisation review, PRV-24 Privacy program monitoring

**Drata DCF:** DCF-32, DCF-65, DCF-115, DCF-120, DCF-526

### Art. 25 — Data protection by design and by default

Type: obligation · Applies to: controller

Build data protection principles into processing design (e.g. pseudonymisation, minimisation) and ensure by default only data necessary for each purpose is processed, including amount, extent, retention and accessibility.

**Key points:** Applies at design time and during processing; Default: not accessible to an indefinite number of people.

**Typical evidence:** Privacy design reviews in SDLC; Default settings evidence.

**Library controls:** GOV-01 Information security and privacy policy set, RSK-01 Risk assessment, ACC-01 Access control policy, ACC-05 Access provisioning with approval, ACC-07 Periodic user access reviews, ACC-09 Role-based access and segregation of duties, CFG-01 Hardening and configuration baselines, VUL-04 Code and dependency scanning, CHG-01 SDLC and change management policy, CHG-03 Peer review and approval before merge, CHG-07 Separate environments and test data, CHG-08 Secure development training and standards, CHG-10 Security requirements and secure architecture, CNF-01 Customer data segregation, CNF-03 Retention schedule and enforced deletion, PRV-11 Privacy by design and default review, PRV-12 Purpose limitation and minimisation review, PRV-21 Pseudonymisation and anonymisation standard, AI-05 AI risk management and data governance

**Drata DCF:** DCF-32, DCF-65, DCF-115, DCF-117, DCF-120

### Art. 26 — Joint controllers

Type: obligation · Applies to: controller

Joint controllers set out their respective responsibilities in an arrangement, make its essence available to individuals; individuals can exercise rights against each.

**Typical evidence:** Joint-controller arrangements.

**Library controls:** PRV-03 Privacy notices, PRV-18 Joint controller arrangements

### Art. 27 — Representatives of controllers or processors not established in the Union

Type: obligation · Applies to: both

Non-EU controllers/processors caught by Art. 3(2) designate in writing an EU representative, unless processing is occasional, low-risk and excludes large-scale special-category data, or they are a public body.

**Typical evidence:** Representative appointment; Representative named in notices.

**Library controls:** PRV-14 EU/EEA representative

### Art. 28 — Processor

Type: obligation · Applies to: both

Controllers only use processors giving sufficient guarantees; processing is governed by a contract with mandatory terms (documented instructions, confidentiality, security, sub-processor conditions, assistance with rights/security/DPIA, deletion or return, audits); processors need prior authorisation for sub-processors and flow obligations down.

**Key points:** Art. 28(3)(a)-(h) contract terms; General authorisation requires notice of changes and right to object; Processor that determines purposes becomes a controller (28(10)).

**Typical evidence:** DPAs; Sub-processor list and notices; Vendor due diligence.

**Library controls:** HR-02 Employment and contractor terms, ACC-11 Restricted and logged access to production and customer data, INC-08 Third-party breach reporting instructions, CHG-11 Outsourced development oversight, PHY-02 Data center controls via subservice provider, VND-01 Vendor management policy and inventory, VND-02 Vendor due diligence, VND-03 Annual vendor compliance review, VND-04 Vendor agreements, VND-05 Data processing agreements, VND-06 Sub-processor register and change notice, VND-07 Vendor offboarding, CNF-02 Confidentiality agreements, CNF-04 Customer data deletion on termination, PRV-17 Processor obligations, AI-11 AI value-chain and GPAI obligations

**Drata DCF:** DCF-531, DCF-535, DCF-537

### Art. 29 — Processing under the authority of the controller or processor

Type: obligation · Applies to: both

Processors and anyone acting under the controller's or processor's authority only process personal data on the controller's instructions unless required by law.

**Typical evidence:** Confidentiality terms; Access restrictions; Instructions documented.

**Library controls:** HR-02 Employment and contractor terms, ACC-01 Access control policy, ACC-05 Access provisioning with approval, ACC-09 Role-based access and segregation of duties, ACC-11 Restricted and logged access to production and customer data, VND-05 Data processing agreements, PRV-17 Processor obligations

**Drata DCF:** DCF-531, DCF-537

### Art. 30 — Records of processing activities

Type: obligation · Applies to: both

Controllers and processors keep written records of processing (controller: purposes, categories, recipients, transfers, retention, security; processor: controllers served, categories of processing, transfers, security), available to the supervisory authority; limited exemption for organisations under 250 staff.

**Key points:** Exemption rarely applies (not occasional, risky, or special-category processing); Proposed SME relief under Omnibus IV not yet law.

**Typical evidence:** RoPA (controller and processor versions).

**Library controls:** GOV-09 Privacy program scope and accountability, COM-05 Architecture, network and data-flow diagrams, PRV-01 Records of processing activities (RoPA), PRV-23 Recipient and disclosure register, AI-01 AI system inventory and role classification

**Drata DCF:** DCF-535, DCF-536

### Art. 31 — Cooperation with the supervisory authority

Type: obligation · Applies to: both

Controllers, processors and representatives cooperate with the supervisory authority on request.

**Typical evidence:** Regulator correspondence log; Response procedure.

**Library controls:** GOV-10 Contact with authorities and special interest groups, PRV-19 Supervisory authority cooperation

**Drata DCF:** DCF-535

### Art. 32 — Security of processing

Type: obligation · Applies to: both

Implement risk-appropriate technical and organisational measures, including as appropriate pseudonymisation and encryption, ongoing confidentiality/integrity/availability/resilience, timely restoration after incidents, and regular testing of effectiveness; ensure personnel only process on instructions.

**Key points:** Risk-based, state of the art and cost considered; Codes/certification can help demonstrate (32(3)).

**Typical evidence:** Security policies; Risk assessment; Encryption, access control, backup, testing evidence.

**Library controls:** GOV-01 Information security and privacy policy set, GOV-07 Control monitoring and internal evaluation, GOV-11 Intellectual property and records protection, HR-02 Employment and contractor terms, HR-03 Security awareness training, HR-04 Data protection training, HR-06 Disciplinary process, HR-07 Offboarding, HR-08 Remote working, RSK-01 Risk assessment, RSK-02 Risk treatment plan, RSK-05 Threat intelligence, COM-05 Architecture, network and data-flow diagrams, AST-01 Asset inventory, AST-02 Data classification, AST-03 Secure disposal of media and devices, AST-04 Mobile device management, END-01 Endpoint disk encryption, END-02 Anti-malware / EDR, END-03 Automatic security updates, END-04 Screen lock, END-05 Password manager, AST-05 Labelling and information transfer, ACC-01 Access control policy, ACC-02 Unique user IDs, ACC-03 Multi-factor authentication, ACC-04 Authentication standards and session management, ACC-05 Access provisioning with approval, ACC-06 Timely access removal, ACC-07 Periodic user access reviews, ACC-08 Privileged access management, ACC-09 Role-based access and segregation of duties, ACC-10 Secrets and service account management, ACC-11 Restricted and logged access to production and customer data, NET-01 Network security controls, NET-02 Network segmentation and environment separation, NET-03 Secure remote access, NET-04 WAF and DDoS protection, NET-05 Intrusion and threat detection, CRY-01 Encryption at rest, CRY-02 Encryption in transit, CRY-03 Cryptographic key management, CFG-01 Hardening and configuration baselines, VUL-01 Vulnerability scanning, VUL-02 Penetration testing, VUL-03 Vulnerability remediation SLAs, VUL-04 Code and dependency scanning, LOG-01 Logging and monitoring policy, LOG-02 Centralised security logging, LOG-03 Alerting and event triage, OPS-03 Software installation and privileged utilities, INC-03 Incident response testing, CHG-01 SDLC and change management policy, CHG-05 Restricted deployment to production, CHG-07 Separate environments and test data, CHG-08 Secure development training and standards, CHG-09 Source code access restriction, CHG-10 Security requirements and secure architecture, BCP-01 Business continuity and disaster recovery plan, BCP-02 BC/DR testing, BCP-03 Backups, BCP-04 Backup monitoring, BCP-05 Backup restore testing, BCP-06 Capacity and performance monitoring, BCP-07 Redundancy and load balancing, PHY-01 Office physical access, PHY-02 Data center controls via subservice provider, PHY-03 Clear desk and clear screen, PHY-04 Equipment and facility protection, CNF-01 Customer data segregation, CNF-05 Data loss prevention, PIN-05 Storage integrity, PRV-17 Processor obligations, PRV-21 Pseudonymisation and anonymisation standard, PRV-25 Security of processing assessment, AI-08 AI logging and monitoring

**Drata DCF:** DCF-13, DCF-15, DCF-18, DCF-19, DCF-25

### Art. 33 — Notification of a personal data breach to the supervisory authority

Type: obligation · Applies to: both

Controllers notify the competent supervisory authority without undue delay and where feasible within 72 hours of becoming aware, unless the breach is unlikely to result in risk; late notifications give reasons; processors notify controllers without undue delay; all breaches are documented.

**Key points:** 72 hours from awareness; Phased notification allowed (33(4)); Document every breach (33(5)).

**Typical evidence:** Breach register; Notification records and timestamps.

**Library controls:** LOG-03 Alerting and event triage, INC-01 Incident response plan and team, INC-02 Security event tracking, INC-04 Post-incident review, INC-05 Personal data breach assessment and authority notification, INC-06 Notification of individuals and customers, INC-07 Breach register, INC-08 Third-party breach reporting instructions, AI-09 Post-market monitoring and serious incident reporting

**Drata DCF:** DCF-130

### Art. 34 — Communication of a personal data breach to the data subject

Type: obligation · Applies to: controller

Where a breach is likely to result in high risk, the controller informs affected individuals without undue delay in clear language, unless data was rendered unintelligible (e.g. encrypted), risk was mitigated, or it would involve disproportionate effort (then public communication).

**Typical evidence:** Notification decision log; Notices sent.

**Library controls:** END-01 Endpoint disk encryption, CRY-01 Encryption at rest, INC-01 Incident response plan and team, INC-06 Notification of individuals and customers

**Drata DCF:** DCF-135

### Art. 35 — Data protection impact assessment

Type: obligation · Applies to: controller

Before processing likely to result in high risk (notably systematic profiling with significant effects, large-scale special-category data, systematic large-scale monitoring of public areas, and items on national lists), carry out a DPIA describing processing, necessity and proportionality, risks and measures; seek DPO advice; review on change.

**Key points:** National DPIA lists apply; EDPB criteria: two or more usually means DPIA.

**Typical evidence:** DPIA screening records; DPIAs with DPO advice.

**Library controls:** GOV-09 Privacy program scope and accountability, RSK-04 Significant change assessment, PRV-10 DPIA procedure, AI-02 Risk classification and prohibited-practice screening, AI-05 AI risk management and data governance, AI-10 Fundamental rights impact assessment

**Drata DCF:** DCF-526, DCF-535, DCF-538

### Art. 36 — Prior consultation

Type: obligation · Applies to: controller

Consult the supervisory authority before processing where a DPIA shows high risk that the controller cannot mitigate.

**Key points:** Authority has up to 8 weeks (+6) to advise.

**Typical evidence:** Prior consultation records.

**Library controls:** PRV-10 DPIA procedure

**Drata DCF:** DCF-535, DCF-538

### Art. 37 — Designation of the data protection officer

Type: obligation · Applies to: both

Designate a DPO where processing is by a public authority, or core activities involve large-scale regular and systematic monitoring or large-scale special-category/criminal data, or national law requires it; publish contact details and notify the supervisory authority.

**Key points:** Document the assessment if no DPO is appointed; National law (e.g. Germany) may lower thresholds.

**Typical evidence:** DPO appointment or assessment; Published contact; Authority notification.

**Library controls:** PRV-13 Data protection officer

### Art. 38 — Position of the data protection officer

Type: obligation · Applies to: both

The DPO is involved properly and in time, resourced, independent (no instructions on tasks, no dismissal for performing them), reports to the highest management level, is bound by confidentiality, and avoids conflicts of interest.

**Typical evidence:** DPO reporting line; Conflict-of-interest assessment.

**Library controls:** PRV-13 Data protection officer

### Art. 39 — Tasks of the data protection officer

Type: obligation · Applies to: both

The DPO informs and advises, monitors compliance including training and audits, advises on DPIAs, cooperates with and is the contact point for the supervisory authority.

**Typical evidence:** DPO reports; Monitoring/audit records.

**Library controls:** ISMS-06 Internal audit programme, HR-03 Security awareness training, HR-04 Data protection training, PRV-13 Data protection officer, PRV-24 Privacy program monitoring

### Art. 40 — Codes of conduct

Type: optional · Applies to: both

Associations may draw up codes of conduct; adherence can help demonstrate compliance and serve as a transfer safeguard.

### Art. 41 — Monitoring of approved codes of conduct

Type: optional · Applies to: n/a

Accredited bodies may monitor compliance with approved codes of conduct.

### Art. 42 — Certification

Type: optional · Applies to: both

Voluntary data protection certification mechanisms, seals and marks; certification does not reduce responsibility.

### Art. 43 — Certification bodies

Type: optional · Applies to: n/a

Accreditation and duties of certification bodies.

## Chapter V — Transfers

### Art. 44 — General principle for transfers

Type: obligation · Applies to: both

Transfers to third countries or international organisations, including onward transfers, only take place if Chapter V conditions are met.

**Key points:** Remote access from a third country counts as a transfer.

**Typical evidence:** Transfer register.

**Library controls:** PRV-15 International transfer mechanisms

**Drata DCF:** DCF-532

### Art. 45 — Transfers on the basis of an adequacy decision

Type: obligation · Applies to: both

Transfers may rely on a Commission adequacy decision for the country, territory, sector or organisation.

**Key points:** EU-US Data Privacy Framework covers only certified US recipients.

**Typical evidence:** Adequacy basis per transfer; DPF certification checks.

**Library controls:** PRV-15 International transfer mechanisms

**Drata DCF:** DCF-532

### Art. 46 — Transfers subject to appropriate safeguards

Type: obligation · Applies to: both

Without adequacy, transfers need appropriate safeguards with enforceable rights: standard contractual clauses, BCRs, approved codes or certification, and others; in practice paired with a transfer impact assessment.

**Key points:** SCCs: Commission Decision 2021/914, correct module; Transfer impact assessment and supplementary measures.

**Typical evidence:** Signed SCCs; TIAs.

**Library controls:** PRV-15 International transfer mechanisms

**Drata DCF:** DCF-532

### Art. 47 — Binding corporate rules

Type: obligation · Applies to: both

Intra-group transfers may rely on BCRs approved by the competent authority, with required content.

**Key points:** Only relevant if BCRs are used.

**Typical evidence:** Approved BCRs.

**Library controls:** PRV-15 International transfer mechanisms

**Drata DCF:** DCF-535

### Art. 48 — Transfers or disclosures not authorised by Union law

Type: obligation · Applies to: both

A third-country court or authority judgment requiring transfer is only recognised if based on an international agreement such as an MLAT.

**Typical evidence:** Government request procedure and log.

**Library controls:** PRV-16 Government and law-enforcement request handling

**Drata DCF:** DCF-535

### Art. 49 — Derogations for specific situations

Type: obligation · Applies to: both

Without adequacy or safeguards, transfers may rely on narrow derogations (explicit consent, contract necessity, public interest, legal claims, vital interests, public register, or a limited compelling-legitimate-interests case with notice to the authority).

**Key points:** Interpret restrictively; not for systematic transfers.

**Typical evidence:** Derogation assessments.

**Library controls:** PRV-15 International transfer mechanisms

**Drata DCF:** DCF-532

## Chapters VI–VII — Authorities, cooperation, EDPB
- **Art. 50 International cooperation for the protection of personal data** — authority/EDPB provision; no direct organisational duty.
- **Art. 51 Supervisory authority** — authority/EDPB provision; no direct organisational duty.
- **Art. 52 Independence** — authority/EDPB provision; no direct organisational duty.
- **Art. 53 General conditions for the members of the supervisory authority** — authority/EDPB provision; no direct organisational duty.
- **Art. 54 Rules on the establishment of the supervisory authority** — authority/EDPB provision; no direct organisational duty.
- **Art. 55 Competence** — authority/EDPB provision; no direct organisational duty.
- **Art. 56 Competence of the lead supervisory authority** — authority/EDPB provision; no direct organisational duty.
- **Art. 57 Tasks** — authority/EDPB provision; no direct organisational duty.
- **Art. 58 Powers** — authority/EDPB provision; no direct organisational duty.
- **Art. 59 Activity reports** — authority/EDPB provision; no direct organisational duty.
- **Art. 60 Cooperation between the lead supervisory authority and the other supervisory authorities concerned** — authority/EDPB provision; no direct organisational duty.
- **Art. 61 Mutual assistance** — authority/EDPB provision; no direct organisational duty.
- **Art. 62 Joint operations of supervisory authorities** — authority/EDPB provision; no direct organisational duty.
- **Art. 63 Consistency mechanism** — authority/EDPB provision; no direct organisational duty.
- **Art. 64 Opinion of the Board** — authority/EDPB provision; no direct organisational duty.
- **Art. 65 Dispute resolution by the Board** — authority/EDPB provision; no direct organisational duty.
- **Art. 66 Urgency procedure** — authority/EDPB provision; no direct organisational duty.
- **Art. 67 Exchange of information** — authority/EDPB provision; no direct organisational duty.
- **Art. 68 European Data Protection Board** — authority/EDPB provision; no direct organisational duty.
- **Art. 69 Independence** — authority/EDPB provision; no direct organisational duty.
- **Art. 70 Tasks of the Board** — authority/EDPB provision; no direct organisational duty.
- **Art. 71 Reports** — authority/EDPB provision; no direct organisational duty.
- **Art. 72 Procedure** — authority/EDPB provision; no direct organisational duty.
- **Art. 73 Chair** — authority/EDPB provision; no direct organisational duty.
- **Art. 74 Tasks of the Chair** — authority/EDPB provision; no direct organisational duty.
- **Art. 75 Secretariat** — authority/EDPB provision; no direct organisational duty.
- **Art. 76 Confidentiality** — authority/EDPB provision; no direct organisational duty.

## Chapter VIII — Remedies, liability, penalties

### Art. 77 — Right to lodge a complaint with a supervisory authority

Type: remedy · Applies to: n/a

Individuals may complain to a supervisory authority, in particular where they live, work or the infringement occurred. Controllers must tell individuals about this right in notices and in refusals.

**Key points:** Mention in Art. 13/14 notices and DSAR refusals.

**Library controls:** PRV-22 Privacy inquiries and complaints

### Art. 78 — Right to an effective judicial remedy against a supervisory authority

Type: remedy · Applies to: n/a

Judicial remedy against authority decisions.

### Art. 79 — Right to an effective judicial remedy against a controller or processor

Type: remedy · Applies to: n/a

Individuals may sue controllers or processors for infringements of their rights.

### Art. 80 — Representation of data subjects

Type: remedy · Applies to: n/a

Non-profit bodies may represent individuals; member states may allow independent actions.

### Art. 81 — Suspension of proceedings

Type: remedy · Applies to: n/a

Coordination of parallel court proceedings.

### Art. 82 — Right to compensation and liability

Type: remedy · Applies to: both

Anyone suffering material or non-material damage may claim compensation; processors are liable where they breach processor obligations or instructions; joint liability with recourse.

**Key points:** Drives contract liability allocation in DPAs.

### Art. 83 — General conditions for imposing administrative fines

Type: penalty · Applies to: both

Fines must be effective, proportionate and dissuasive; up to EUR 10M or 2% of worldwide annual turnover for listed obligations (e.g. Arts. 8, 11, 25-39, 42, 43) and up to EUR 20M or 4% for principles, lawful basis, consent, rights, transfers and non-compliance with orders.

**Key points:** Higher of fixed amount and percentage for undertakings.

### Art. 84 — Penalties

Type: penalty · Applies to: n/a

Member states set other penalties, including criminal penalties where they choose.

## Chapter IX — Specific processing situations

### Art. 85 — Processing and freedom of expression and information

Type: member-state · Applies to: n/a

Member states reconcile data protection with journalism, academic, artistic and literary expression.

### Art. 86 — Processing and public access to official documents

Type: member-state · Applies to: n/a

Public-access rules for official documents may be reconciled with data protection.

### Art. 87 — Processing of the national identification number

Type: member-state · Applies to: n/a

Member states may set conditions for processing national ID numbers.

**Key points:** Check national rules before processing ID numbers.

### Art. 88 — Processing in the context of employment

Type: member-state · Applies to: n/a

Member states may set more specific rules for employee data processing.

**Key points:** Check national employment data rules (e.g. Norway's regulations on employer access to email).

### Art. 89 — Safeguards and derogations relating to processing for archiving purposes in the public interest, scientific or historical research purposes or statistical purposes

Type: member-state · Applies to: n/a

Safeguards (e.g. pseudonymisation) and possible derogations from rights for research, statistics and archiving.

### Art. 90 — Obligations of secrecy

Type: member-state · Applies to: n/a

Member states may limit authority investigative powers over professional-secrecy holders.

### Art. 91 — Existing data protection rules of churches and religious associations

Type: member-state · Applies to: n/a

Existing comprehensive church rules may continue if brought in line with the GDPR.

## Chapters X–XI — Delegated acts, final provisions

### Art. 92 — Exercise of the delegation

Type: final · Applies to: n/a

Commission delegated-act powers.

### Art. 93 — Committee procedure

Type: final · Applies to: n/a

Committee procedure for implementing acts.

### Art. 94 — Repeal of Directive 95/46/EC

Type: final · Applies to: n/a

Repeals the 1995 Data Protection Directive.

### Art. 95 — Relationship with Directive 2002/58/EC

Type: final · Applies to: n/a

No additional obligations where the ePrivacy Directive already sets specific obligations with the same objective; cookie and electronic-marketing consent rules come from ePrivacy national law.

**Key points:** Cookie consent is an ePrivacy requirement using the GDPR consent standard.

### Art. 96 — Relationship with previously concluded Agreements

Type: final · Applies to: n/a

Pre-2016 international agreements remain until amended.

### Art. 97 — Commission reports

Type: final · Applies to: n/a

Commission evaluation reports.

### Art. 98 — Review of other Union legal acts on data protection

Type: final · Applies to: n/a

Commission may propose amendments to other EU data protection acts.

### Art. 99 — Entry into force and application

Type: final · Applies to: n/a

Entered into force 24 May 2016; applies from 25 May 2018.
