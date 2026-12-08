# Change Management Policy

> Policy template from the organization's Drata-generated policy set. Organization names, people, contacts and version history were removed and replaced with placeholders. Treat as a starting point: adapt scope, roles, tools and timelines, then approve and version it in the organization's own system.

- Category: Security
- Source label: changemanagementpolicy-v1-1
- Library controls: CHG-01, CHG-02, CHG-03, CHG-04, CHG-05, CHG-06
- SOC 2: CC5.1, CC5.2, CC5.3, CC6.1, CC8.1, PI1.3
- GDPR: Art. 25, Art. 32

---

Change Management Policy
[Organization]
____________________________________________________________________________
1. Purpose
This policy establishes a structured and auditable process for managing changes to [Organization]’s software
systems, infrastructure, and client environments.
It ensures that all modifications are:
• Reviewed and approved by appropriate stakeholders,
• Tested and validated before implementation,
• Secure, compliant, and traceable under SOC 2, HIPAA, and GDPR, and
• Consistent with the secure software development life cycle (SDLC) defined in the Software Development
Policy.
2. Scope
This policy applies to:
• All software, infrastructure, and configurations developed, maintained, or deployed by [Organization] on
premise or cloud-based.
• All employees, contractors, and partners involved in software engineering, operations, security, or support.
• All types of changes, including:
◦ Source code updates
◦ Security patches and upgrades
3. Relationship to SDLC
This Change Management Policy is a continuation of the Deployment and Maintenance phases in the SDLC.
All changes must follow SDLC requirements for secure coding, testing, approval, and documentation before reaching
the deployment stage.
No deployment or production change may occur outside this policy.
4. Definitions
Term Definition
Change Any addition, modification, or removal of software, infrastructure, or configurations that may affect
system behavior, security, or compliance.
Standard
Change Pre-approved, low-risk, routine change (e.g., applying minor security patches).
Normal A planned change requiring risk assessment, testing, and approval before deployment.
5. Roles and Responsibilities
Note: These roles directly align with the SDLC policy’s defined responsibilities for secure development, compliance,
and delivery oversight.
6. Change Management Process
6.1 Change Request (CR) Submission
All changes must begin with a formal Change Request documented in the change management system (e.g., Jira,
ServiceNow).
The CR must include:
• Description and justification of the change
• Type of change, mappable to the change definition table
• Risk and impact assessment
• Dependencies
• Rollback plan if applicable*
• Link to related SDLC artifacts (requirements, code commits, test cases)
* Regarding rollback of code changes: Rollback at code change level is automatically available through code
repositories, and need no specific plan unless there are specific circumstances requiring it. The standard rollback plan is
that changes will not be rolled back if problems are encountered, but the problems will be directly addressed instead.
Term Definition
Change
Emergency
Change A change implemented urgently to resolve a critical issue or security vulnerability.
Role Responsibilities
Head of Engineering Ensures engineering teams follow secure coding and testing standards before requesting
production deployment.
Product Owner Reviews proposed changes for business impact, customer implications, and privacy
considerations.
Security Manager Reviews all changes for security and compliance risk; validates threat mitigation and
approves high-risk or emergency changes.
Chief Delivery
Officer (CDO)
Approves deployment schedules, ensures alignment with client commitments, and chairs the
CAB.
Compliance Officer Confirms that changes meet SOC 2, HIPAA, and GDPR requirements
Change Owner Manages the change lifecycle, including documentation, testing, and rollback planning.
QA Team Validates all changes through regression, functional, and security testing.
Support Team Communicates planned and completed changes to clients and internal stakeholders.
6.2 Risk and Impact Assessment
• The Security Manager and Change Owner assess potential security, privacy, and operational impact where
applicable.
• High-risk changes (e.g., those involving PHI or PII) require security review before approval.
6.3 Approval
• Standard Changes – Pre-approved as defined in documented procedures.
• Normal Changes – Reviewed and approved by R&D Management.
• Emergency Changes / Hot fixes – Implemented under Security Manager and CDO oversight, with a
retrospective review required.
Approval of program code:
• All code changes must undergo peer review by someone other than the author before merging into any branch
that may be deployed to production. Version control tooling enforces review, archival, and rollback
capabilities.
• All code changes are tracked automatically by a code repository system, enforcing all changes to be archived,
auditable and possible to roll back.
6.4 Testing and Validation
All Normal and Emergency changes must be validated before production release:
• Conduct functional, regression, and security testing per SDLC standards.
• Test environments must not contain real PHI or PII unless de-identified and approved by the Compliance
Officer.
• Test results must be linked to the Change Request record.
6.5 Implementation in [Organization] hosted cloud environments
• Changes must be deployed by authorized personnel only.
• Deployment steps and rollback/mitigation procedures must be clearly documented.
• All deployments must be traceable to build numbers, associated change logs, and corresponding code
commits.
6.6 Post-Implementation Review
• Evaluate success, document deviations, and record lessons learned.
• Any incidents or regressions are tracked.
• The Change Owner is responsible for initiating the post-implementation review, with participation from
Security and QA as needed.
7. Documentation and Auditability
All change records must include or link to:
• Change Request ID and a classification (Standard/Normal/Emergency or equivalents that clearly map to
these).
• Approvals and sign-offs.
• Test results and deployment logs.
• Rollback documentation, if applicable.
• Audit evidence may be produced automatically via CI/CD, version control, or ticketing system exports.
Post-implementation review notes do not need to be located with the individual change requests, as changes are
deployed at group level, but there must be a trail between the individual change request and the post-implementation
review notes for auditability.
Records must be retained for at least 3 years and remain accessible for SOC 2, HIPAA, and GDPR audits.
Audit trails must allow traceability from requirements through code commits to deployed changes.
8. Compliance
Failure to follow this policy may lead to unapproved or insecure changes, regulatory noncompliance, or service
disruption.
Violations may result in corrective or disciplinary action in accordance with company policy.
9. Policy Review
This policy must be reviewed annually or after significant updates to technology, compliance frameworks, or
organizational structure.
Revisions must be approved by the Chief Delivery Officer and Compliance Officer.
Policy version history
Policy details
Policy name
Change Management Policy
Renewal date
January 20, 2027
Description
This policy establishes the company's processes to manage changes across the organization in a well-communicated, planned and
predictable manner that minimizes unplanned outages and unforeseen system issues.
