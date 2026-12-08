# HIPAA

Full requirement catalog: [hipaa-requirements.md](../../catalogs/hipaa-requirements.md). Mapped controls: [control-library.md](../../catalogs/control-library.md).

Status as of 2026-12-07. Re-verify before relying on dates.

## Law in force

- **45 CFR Parts 160 and 164**: Privacy Rule (Part 164 Subpart E), Security Rule (Subpart C, 164.302–318), Breach Notification Rule (Subpart D, 164.400–414), Enforcement Rule (Part 160).
- **Security Rule update still proposed.** HHS OCR published a Notice of Proposed Rulemaking on 6 January 2025 (90 FR 898) that would, among other things, remove the "addressable" distinction and require MFA, encryption, asset inventories, network maps, vulnerability scanning and penetration testing. As of late 2026 no final rule has been published; the Unified Agenda lists final action as a long-term item targeted for July 2027. The current Security Rule is what OCR enforces. Treat the NPRM as a direction of travel and a good-practice benchmark, not a requirement.
- **Recent final change:** covered entities had to update Notices of Privacy Practices by 16 February 2026 for the Part 2 (substance use disorder records) alignment.
- **Recognized security practices:** under the 2021 HITECH amendment (Pub. L. 116-321), OCR considers whether recognized security practices (e.g. NIST CSF, HHS 405(d) HICP) were in place for the prior 12 months when setting penalties and audit outcomes. Document them.

Primary sources: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164 and https://www.hhs.gov/hipaa.

## Applicability

- **Covered entities:** health plans, healthcare clearinghouses, and healthcare providers that conduct standard electronic transactions.
- **Business associates:** create, receive, maintain or transmit PHI on behalf of a covered entity (and subcontractors of BAs). Directly liable for the Security Rule, breach notification to the covered entity, and certain Privacy Rule provisions.
- A **business associate agreement** (164.504(e), 164.314(a)) is required before PHI flows.
- Software vendors that never touch PHI (e.g. fully customer-hosted with no vendor access) may not be BAs. Decide from actual data flows and access, not marketing.
- There is **no HIPAA certification**. "HIPAA compliant" claims are self-assertions; third-party attestations (SOC 2 + HIPAA mapping, HITRUST) are optional.

## Security Rule map

| Safeguard | Section | Standards |
| --- | --- | --- |
| Administrative | 164.308 | Security management process (risk analysis, risk management, sanction policy, information system activity review); assigned security responsibility; workforce security; information access management; security awareness and training; security incident procedures; contingency plan (backup, DR, emergency mode, testing, criticality analysis); evaluation; BA contracts |
| Physical | 164.310 | Facility access, workstation use and security, device and media controls |
| Technical | 164.312 | Access control (unique IDs, emergency access, automatic logoff, encryption), audit controls, integrity, person or entity authentication, transmission security |
| Organizational | 164.314 | BA contracts, group health plan requirements |
| Documentation | 164.316 | Written policies and procedures; retain documentation 6 years from creation or last effective date; review periodically |

"Addressable" implementation specifications must be assessed: implement, implement an equivalent alternative, or document why neither is reasonable and appropriate. Never treat addressable as optional.

The **risk analysis** (164.308(a)(1)(ii)(A)) must be accurate and thorough, enterprise-wide across all ePHI. It is the most frequent OCR enforcement finding.

## Breach Notification Rule

- Impermissible use or disclosure of unsecured PHI is presumed a breach unless a documented four-factor risk assessment shows a low probability of compromise (164.402).
- Individuals: without unreasonable delay, no later than 60 calendar days after discovery (164.404).
- HHS: 500 or more individuals → at the same time as individual notice; fewer than 500 → log and report within 60 days after the end of the calendar year (164.408).
- Media: more than 500 residents of a state or jurisdiction (164.406).
- Business associate → covered entity: without unreasonable delay, no later than 60 days after discovery (164.410); BAAs often set shorter periods.
- Encryption consistent with HHS guidance makes PHI "secured" and outside the notification duty.
- State breach laws apply in parallel and may be stricter (e.g. California's 30-day rule; see [CCPA](ccpa.md)).

## Privacy Rule highlights

Minimum necessary, permitted uses and disclosures, individual rights (access within 30 days, extendable once by 30), Notice of Privacy Practices, de-identification (safe harbor or expert determination). Check current status of any recent Privacy Rule amendments before advising, since some have been challenged in court.

## Pitfalls

- No documented risk analysis, or one that covers only the EHR.
- BAAs missing for cloud, logging, support or AI vendors that can see PHI.
- Assuming a SOC 2 report satisfies HIPAA without mapping and gap review.
- Planning to the NPRM's dates as if they were law.
