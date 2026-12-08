# Disaster Recovery Plan

> Policy template from the organization's Drata-generated policy set. Organization names, people, contacts and version history were removed and replaced with placeholders. Treat as a starting point: adapt scope, roles, tools and timelines, then approve and version it in the organization's own system.

- Category: Continuity
- Source label: disasterrecoveryplan-v4
- Library controls: BCP-01, BCP-02, BCP-05
- SOC 2: A1.2, A1.3, CC5.3, CC7.5, CC9.1
- GDPR: Art. 32

---

Disaster Recovery Plan
for
[Organization]
Disaster Recovery Plan
Purpose
This policy establishes procedures to recover [Organization] following a disruption resulting from a disaster. This Disaster
Recovery Policy is maintained by the operations manager and owned by the CTO in [Organization].
Background
The following objectives have been established for this plan:
• Maximize the effectiveness of contingency operations through an established plan that consists of the
following phases:
◦ Notification/Activation phase to detect and assess damage and to activate the plan.
◦ Recovery phase to restore temporary operations and recover damage done to the original system.
◦ Reconstitution phase to restore system processing capabilities to normal operations.
• Identify the activities, resources, and procedures needed to carry out [Organization] core activities during prolonged
interruptions to normal operations.
• Identify and define the impact of interruptions to [Organization] systems.
• Assign responsibilities to designated personnel and provide guidance for recovering [Organization] systems during
prolonged periods of interruption to normal operations.
• Ensure coordination with other [Organization] staff who will participate in the Disaster Recovery Planning
strategies.
• Ensure coordination with external points of contact and vendors who will participate in the Disaster Recovery
Planning strategies.
Examples of the types of disasters that would initiate this plan are natural disasters, political disturbances, man-made
disasters, external human threats, and external/internal malicious activities.
[Organization] defines two categories of systems from a disaster recovery perspective:
Critical Systems
These are the systems needed to develop the application and database connectors required for developing and back-
upping of code that make up the application and database connectors. These systems, if unavailable, affect the
development and must be restored, or have a process begun to restore them, immediately upon becoming unavailable.
Non-critical Systems
These are all systems that are not considered critical by the definition above. These systems, while they may affect the
performance and overall security of critical systems, do not prevent Critical systems from functioning and being
accessed appropriately. These systems are restored at a lower priority than critical systems.
There are many potential disruptive threats which can occur at any time and affect the normal business process. We
have considered a wide range of potential threats and the results of our deliberations are included in this section. Each
potential environmental disaster or emergency has been examined. The focus here is on the level of business disruption
which could arise from each type of disaster.
The [Organization] IT Risk Assessment documents a full detailed assessment of threats.
Testing and Maintenance
The Security Officer shall establish criteria for the validation and testing of a Disaster Recovery Plan, an annual test
schedule, and ensure implementation of the test. This process will also serve as training for personnel involved in the
plan's execution. At a minimum, the Disaster Recovery Plan shall be tested annually. The types of validation/testing
exercises include tabletop and technical testing.
1. Tabletop Testing
2. Technical Testing
a. Disaster Recovery Procedures
i. Notification and Activation Phase
ii. Recovery Phase
iii. Reconstitution Phase
Tabletop Testing
The primary objective of the tabletop test is to ensure designated personnel are knowledgeable and capable of
performing the notification/activation requirements and procedures as outlined in the Disaster Recovery Plan, in a
timely manner. The exercises include, but are not limited to:
• Testing to validate the ability to respond to a crisis in a coordinated, timely, and effective manner, by
simulating the occurrence of a specific crisis.
Technical Testing
The primary objective of the technical test is to ensure the communication processes and recovery processes can
function at an alternate site to perform the functions and capabilities of the system within the designated requirements.
Technical testing shall include, but is not limited to:
• Process from backup system at the alternate site
• Restore system using backups and download source code from the escrow account
This phase addresses the initial actions taken to detect and assess damage inflicted by a disruption to [Organization]. Based on
the assessment of the Event, sometimes according to the [Organization] Incident Response Policy, the Disaster Recovery Plan
may be activated by the Security Officer and/or CTO.
Notification Sequence
• The first responder is to notify the CTO. All known information must be relayed to the CTO.
• The CTO is to contact the rest of the team and inform them of the event. The CTO is to begin assessment
procedures.
• The CTO is to notify team members and direct them to complete the assessment procedures outlined below to
determine the extent of damage and estimated recovery time. If damage assessment cannot be performed
locally because of unsafe conditions, the CTO is to follow the steps below.
Damage Assessment
• The CTO is to logically assess damage, gain insight into whether the infrastructure is salvageable, and begin
to formulate a plan for recovery.
Alternate Assessment
• Upon notification, the CTO is to follow the procedures for damage assessment with combined DevOps and
Web Services Teams.
• The [Organization] Disaster Recovery Plan is to be activated if one or more of the following criteria are met:
◦ [Organization] development systems will be unavailable for more than 48 business hours.
◦ Hosting facility is damaged and will be unavailable for more than 24 business hours.
◦ Other criteria, as appropriate and as defined by [Organization].
• If the plan is to be activated, the CTO is to notify and inform team members of the details of the event and if
relocation is required.
• Upon notification from the CTO, group leaders and managers are to notify their respective teams. Team
members are to be informed of all applicable information and prepared to respond and relocate if necessary.
• The CTO is to notify the hosting facility partners that a contingency event has been declared and to install any
necessary code (as determined by damage assessment) at an alternate site.
• The CTO is to notify remaining personnel and executive leadership on the general status of the incident.
• Notification can be delivered via message, email, or phone.
This section provides procedures for recovering the code repository at an alternate site, whereas other efforts are
directed to repair damage to the original system and capabilities.
The following procedures are for recovering the [Organization] infrastructure at the alternate site. Procedures are outlined per
team required. Each procedure should be executed in the sequence it is presented to maintain efficient operations.
Recovery Goal
The goal is to rebuild [Organization] infrastructure back to development state. The tasks outlined below are not sequential and
some can be run in parallel.
1. Contact Partners and Customers affected.
2. Assess damage to the environment.
3. Begin replication of new environment using automated and tested scripts. At this point it is determined
whether to recover in Rackspace, AWS, GCP, Heroku, Azure, or another cloud environment.
4. Test new environment using pre-written tests.
5. Test logging, security, and alerting functionality.
6. Assure systems are appropriately patched and up to date.
7. Deploy environment to production.
8. Update DNS to new environment.
This section discusses activities necessary for restoring [Organization] development at the original or new environment. The
goal is to restore full operations within 24 hours of a disaster or outage. When the infrastructure at the original or new
site has been restored, [Organization] operations at the alternate site may be transitioned back. The goal is to provide a
seamless transition of operations from the alternate site to the original site.
Original or New Site Restoration
• Begin replication of new environment using automated and tested scripts (DevOps)
• Test new environment using pre-written tests (Web Services)
• Test logging, security, and alerting functionality (DevOps)
• Deploy environment to production (Web Services)
• Assure systems are appropriately patched and up-to-date (DevOps)
• Update DNS to new environment (DevOps)
Plan Deactivation
If the [Organization] environment is moved back to the original site from the alternative site, cloud services used at the
alternate site should be closed off and all files moved back.
Policy version history
Policy details
Policy name
Disaster Recovery Plan
Renewal date
June 12, 2026
Description
The disaster recovery plan (DRP) is our documented, structured approach that describes how our company can quickly resume work
after an unplanned incident. The aim is to focus on development of [Organization] as this is regarded business critical, in the long run
