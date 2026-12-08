# GDPR

Full requirement catalog: [gdpr-articles.md](../../catalogs/gdpr-articles.md). Mapped controls: [control-library.md](../../catalogs/control-library.md).

Status as of 2026-12-07. Re-verify before relying on dates.

## Law in force

- **Regulation (EU) 2016/679**, applying since 25 May 2018, unchanged in substance since then. Applies across the EEA (including Norway, Iceland, Liechtenstein) through the EEA Agreement; in Norway via personopplysningsloven, supervised by Datatilsynet.
- National implementing laws add rules (employee data, age of consent, ID numbers); check the relevant member state.
- **Pending, not law:** the Digital Omnibus proposal COM(2025) 837 (19 November 2025) would amend the GDPR (personal-data definition, breach reporting, DSAR handling, cookies, AI). The Council agreed its negotiating mandate on 21 October 2026; Parliament had not adopted a position as of late November 2026. Separate SME/small mid-cap record-keeping relief (Omnibus IV) reached provisional agreement in June 2026 and awaits formal adoption. Treat all of these as proposals until published in the Official Journal.
- **Adopted, not yet applicable:** GDPR Procedural Regulation (EU) 2025/2518 on cross-border enforcement, applying from 2 April 2027.

Primary text: https://eur-lex.europa.eu/eli/reg/2016/679/oj. EDPB guidelines: https://www.edpb.europa.eu.

## Applicability

- **Material scope (Art. 2):** processing of personal data, wholly or partly automated, or in a filing system.
- **Territorial scope (Art. 3):** establishment in the EU/EEA; or offering goods/services to, or monitoring the behaviour of, people in the EU/EEA. Non-EU organizations caught by Art. 3(2) appoint a representative (Art. 27) unless an exemption applies.
- **Role per processing activity:** controller, joint controller (Art. 26), processor (Art. 28), sub-processor. One organization often holds different roles for different activities (e.g. controller for its own HR and marketing data, processor for customer data in its SaaS).

## Core obligations (article map)

| Topic | Articles | Evidence anchor |
| --- | --- | --- |
| Principles, accountability | 5, 24 | Policies, RoPA, documented decisions |
| Lawful basis; consent; special categories | 6, 7, 9, 10 | Lawful-basis register, LIAs, consent records |
| Transparency | 12–14 | Privacy notices, versions and dates |
| Data subject rights | 15–22 | DSAR log; respond within one month, extendable by two further months where justified (Art. 12(3)) |
| Privacy by design and default | 25 | Design reviews, default settings |
| Processor contracts | 28 | DPAs with Art. 28(3) terms; sub-processor authorization and flow-down |
| Records of processing | 30 | RoPA (controller and processor versions) |
| Security | 32 | Risk-based measures; testing and evaluation records |
| Breach notification | 33, 34 | Breach log for all breaches; authority notice within 72 hours of awareness unless unlikely to result in risk; individuals without undue delay if high risk; processor notifies controller without undue delay |
| DPIA, prior consultation | 35, 36 | DPIAs for likely high-risk processing; national DPIA lists |
| DPO | 37–39 | Appointment where required, independence, contact published |
| International transfers | 44–49 | Adequacy decision, SCCs (Decision 2021/914) with transfer impact assessment, BCRs, or Art. 49 derogation; EU–US Data Privacy Framework for certified US recipients (check current litigation status) |
| Fines | 83 | Up to €20M or 4% of worldwide annual turnover (higher tier); €10M or 2% (lower tier) |

## Working with the other frameworks

- Art. 32 security is risk-based and not certification-based; ISO 27001 or SOC 2 can evidence it in part but does not establish GDPR compliance.
- A SOC 2 Privacy category or ISO 27701 aligns with but does not equal GDPR.
- AI systems processing personal data are subject to the GDPR and the EU AI Act together; Art. 22 (automated decisions) and DPIAs often overlap with AI Act deployer duties and FRIAs.

## Pitfalls

- Assuming "we're only a processor" covers everything; processors have direct duties (Art. 28–33, 37, 44).
- Treating consent as the default lawful basis.
- RoPA that doesn't match actual systems and vendors.
- Missing the 72-hour clock because "awareness" was defined too late; the clock runs from when the controller is reasonably certain a breach occurred.
