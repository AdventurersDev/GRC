# SOC 2

Full requirement catalog: [soc2-criteria.md](../../catalogs/soc2-criteria.md). Mapped controls: [control-library.md](../../catalogs/control-library.md).

Status as of 2026-12-07. Re-verify before relying on dates.

## Edition in force

- **Criteria:** AICPA 2017 Trust Services Criteria (TSP section 100) with revised points of focus (2022).
- **Description criteria:** 2018 SOC 2 Description Criteria (DC 200) with revised implementation guidance (2022).
- **Pending:** the AICPA published an exposure draft of the **2027 Trust Services Criteria** in late October 2026, with comments due 15 January 2027. If finalized, it would apply to engagements beginning on or after 31 December 2027, with early adoption permitted. Published analyses report a restructured and smaller criteria set with AI risks addressed inside existing criteria rather than a separate AI category. Until the final text is issued, test against the 2017/2022 criteria and flag where the draft would change expectations.

Official resource: https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022

Do not reproduce the AICPA text wholesale. Cite criterion IDs and paraphrase, labelled as paraphrase.

## Structure

| Series | Topic |
| --- | --- |
| CC1 | Control environment (integrity, board oversight, structure, competence, accountability) |
| CC2 | Information and communication (internal and external) |
| CC3 | Risk assessment (objectives, risk identification, fraud risk, change impact) |
| CC4 | Monitoring activities (ongoing/separate evaluations, deficiency communication) |
| CC5 | Control activities (selection, technology general controls, policies) |
| CC6 | Logical and physical access (provisioning, authentication, removal, reviews, encryption, malware, boundary protection) |
| CC7 | System operations (vulnerability/config monitoring, anomaly detection, incident response and recovery) |
| CC8 | Change management |
| CC9 | Risk mitigation (business disruption, vendor and business-partner risk) |
| A1 | Availability (capacity, backup/recovery infrastructure, recovery testing) |
| C1 | Confidentiality (identify/protect, dispose) |
| PI1 | Processing integrity (specifications, inputs, processing, outputs, storage) |
| P1–P8 | Privacy (notice, choice/consent, collection, use/retention/disposal, access, disclosure, quality, monitoring/enforcement) |

Security (common criteria CC1–CC9) is always in scope. The other four categories are selected by the service organization based on commitments. Do not scope every category automatically.

## Engagement concepts

- **Type I:** design and implementation at a point in time. **Type II:** design and operating effectiveness over a period (commonly 3–12 months; first reports are often shorter).
- **System description:** management's description per DC 200, plus management's assertion. Separate workstream from control testing.
- **Subservice organizations:** carve-out (their controls excluded, complementary subservice organization controls, CSOCs, listed) or inclusive. Obtain and review their SOC reports.
- **CUECs:** complementary user-entity controls the customer must operate.
- **Bridge (gap) letter:** management's statement covering time between report end and today. Not independent testing.
- **SOC 3:** general-use summary; no test detail.
- **Exceptions vs qualified opinion:** individual test deviations appear in section 4; the auditor decides whether they lead to a qualified opinion.

## Common evidence patterns (suggestions, not prescribed controls)

- **CC1/CC2:** org chart, board/management meeting minutes, code of conduct acknowledgments, security awareness completion, job descriptions, external commitments (MSA, SLA, trust page).
- **CC3/CC9:** dated risk assessment with treatment decisions, fraud risk consideration, vendor inventory with risk tiers and review records.
- **CC4:** internal audit or control self-assessment records, deficiency tracking.
- **CC6:** user population exports, joiner/mover/leaver tickets reconciled to HR, periodic access reviews with reviewer sign-off and resulting changes, MFA configuration, privileged account list, encryption settings, endpoint protection coverage.
- **CC7:** vulnerability scan results and remediation SLAs, alert populations and triage tickets, incident records with timeline and post-incident review, penetration test report and remediation.
- **CC8:** change population from VCS/CI, approval and peer review evidence, segregation of duties, emergency change handling, deployment logs.
- **A1:** capacity monitoring, backup job population with failure follow-up, restore tests with results, DR/BCP exercise records.
- **C1:** data classification, confidential data inventory, retention and secure disposal records.

Choose actual artifacts from the organization's control, not from this list.

## Pitfalls

- A Type I report does not cover a period.
- A policy statement is not evidence of operation.
- "Continuous monitoring" in a GRC tool is not period-wide evidence unless run history covers the period.
- The cloud provider's SOC 2 does not cover the organization's own controls.
- A future-dated period end cannot be evidenced yet; split elapsed and future coverage.
