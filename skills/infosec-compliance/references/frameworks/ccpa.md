# CCPA / CPRA

Full requirement catalog: [ccpa-requirements.md](../../catalogs/ccpa-requirements.md). Mapped controls: [control-library.md](../../catalogs/control-library.md).

Status as of 2026-12-07. Re-verify before relying on dates and thresholds.

## Law in force

- **California Consumer Privacy Act**, Cal. Civ. Code §1798.100 et seq., as amended by the CPRA (Proposition 24). Regulations: Cal. Code Regs. tit. 11, §7000 et seq. Enforced by the California Privacy Protection Agency (CPPA) and the Attorney General.
- **Updated regulations effective 1 January 2026** add cybersecurity audits, risk assessments and automated decisionmaking technology (ADMT) rules, plus changes to existing rules. Phase-in dates are below.
- **California breach law** (Civ. Code §1798.82, amended by SB 446, effective 1 January 2026) is separate from the CCPA but applies alongside it.

Primary sources: https://cppa.ca.gov/regulations/ and https://leginfo.legislature.ca.gov.

## Applicability

A for-profit entity doing business in California that collects consumers' personal information, determines purposes and means, and meets at least one threshold:

- annual gross revenue above $25 million as adjusted for inflation (the CPPA adjusts in odd-numbered years; the figure was $26,625,000 from 1 January 2025 — check for the 2027 adjustment);
- buys, sells or shares personal information of 100,000 or more consumers or households per year; or
- derives 50% or more of annual revenue from selling or sharing personal information.

"Consumer" means any California resident, including employees, job applicants and B2B contacts. Roles: business, service provider, contractor, third party. Service providers and contractors need contracts with the §7051 terms.

## Core obligations

| Topic | Anchor |
| --- | --- |
| Notice at collection, privacy policy (review at least every 12 months) | §1798.100, 1798.130; regs §7010–7012 |
| Rights: know/access, delete, correct, opt out of sale/sharing, limit use of sensitive PI, non-discrimination | §1798.100–1798.125 |
| Request handling | Confirm receipt within 10 business days; respond within 45 calendar days (one 45-day extension with notice); opt-out requests within 15 business days; keep request records 24 months |
| Opt-out preference signals | Honour Global Privacy Control as a valid opt-out (regs §7025) |
| Data minimization and purpose limitation | §1798.100(c); regs §7002 |
| Reasonable security | §1798.100(e), 1798.81.5; private right of action for breaches caused by failure to maintain reasonable security (§1798.150) |
| Contracts | Service provider/contractor/third-party terms (regs §7051, 7053) |

## 2026 regulations: phase-in

| Obligation | Date |
| --- | --- |
| Risk assessments for processing presenting significant risk (selling/sharing, sensitive PI, ADMT for significant decisions, certain profiling, training ADMT) — new activities assessed before starting | from 1 Jan 2026 |
| Risk assessments for activities already under way before 2026 | by 31 Dec 2027 |
| First risk-assessment attestation and summary submitted to CPPA | by 1 Apr 2028 |
| ADMT used for significant decisions: pre-use notice, opt-out, access, appeal options | from 1 Jan 2027 |
| First cybersecurity audit certification to CPPA | 1 Apr 2028 (revenue over $100M); 1 Apr 2029 ($50M–$100M); 1 Apr 2030 (under $50M) |

**Cybersecurity audit trigger** (verify against the final text): the business derived 50% or more of revenue from selling or sharing PI, or exceeded the revenue threshold and processed PI of 250,000+ consumers or sensitive PI of 50,000+ consumers in the prior year. Audits must be independent and thorough, cover the components listed in the regulations, and documentation must be kept at least 5 years. A SOC 2 or ISO 27001 audit can be reused only where it meets the CCPA audit requirements; map the gap rather than assuming.

## Breach notification (Civ. Code §1798.82, as amended)

Notify affected California residents within **30 calendar days** of discovering or being notified of a breach of unencrypted (or encrypted with compromised key) personal information, subject to the law-enforcement delay and the limited exception in the statute. If more than 500 residents are affected, send a sample notice to the Attorney General within **15 calendar days** after notifying residents. A service holding data it does not own must notify the owner/licensee, who then has 30 days.

## Penalties

Administrative fines per violation (higher for intentional violations and for minors' data), adjusted for inflation; statutory damages under §1798.150 for qualifying breaches. Check current adjusted amounts on the CPPA site.

## Other US states

Around twenty states now have comprehensive privacy laws with different thresholds and rights. This reference covers California only; flag other states when the organization's footprint suggests them.

## Pitfalls

- Treating B2B and employee data as out of scope (exemptions expired 1 January 2023).
- Cookie/pixel sharing for cross-context behavioural advertising that counts as "sharing" without an opt-out.
- Ignoring GPC signals.
- Planning cybersecurity audits around a SOC 2 report without checking the CCPA audit content requirements.
