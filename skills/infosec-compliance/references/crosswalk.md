# Cross-framework mapping

For control-level mappings across all six frameworks use [control-library.md](../catalogs/control-library.md); this page is the domain-level overview.

Use this as a starting point for "does X also cover Y" and for reusing evidence. Every link here is **Related** by default: the topics overlap, but the requirements differ in depth, scope, cadence or legal force. Upgrade a link to **Exact** or **Partial** only after reading both requirements for the specific control and recording what is left over. Keep separate denominators and conclusions per framework.

Link labels: `Exact` (same obligation, evidence fully reusable) / `Partial` (reusable with named residual requirements) / `Related` (same topic, test separately) / `Unverified`.

| Domain | SOC 2 | ISO 27001:2022 | GDPR | HIPAA Security Rule | EU AI Act | CCPA/CPRA |
| --- | --- | --- | --- | --- | --- | --- |
| Governance, roles, policy | CC1, CC2, CC5.3 | 5.1–5.3, A.5.1–5.4 | Art. 5(2), 24, 37–39 | 164.308(a)(2), 164.316 | Art. 17 (QMS), Art. 4 literacy | §1798.100; regs on accountability |
| Risk assessment | CC3, CC9.1 | 6.1.2, 6.1.3, 8.2, 8.3 | Art. 32 (risk-based), Art. 35 DPIA | 164.308(a)(1)(ii)(A)–(B) | Art. 9 (provider), Art. 27 FRIA | Regs Art. 10 risk assessments |
| Asset and data inventory | CC6.1, C1.1 | A.5.9–5.13 | Art. 30 RoPA | 164.310(d) (NPRM would require inventory) | Annex IV technical documentation | Data mapping for notices and rights |
| Access control | CC6.1–CC6.3 | A.5.15–5.18, A.8.2–8.5 | Art. 32 | 164.308(a)(3)–(4), 164.312(a), (d) | Art. 15 cybersecurity | §1798.100(e) reasonable security |
| Cryptography | CC6.1, CC6.7 | A.8.24 | Art. 32(1)(a) | 164.312(a)(2)(iv), (e)(2)(ii) | Art. 15 | §1798.82 encryption safe harbour |
| Logging and monitoring | CC7.2 | A.8.15, A.8.16 | Art. 32(1)(d) | 164.312(b), 164.308(a)(1)(ii)(D) | Art. 12, 19, 26(6) log retention | Cybersecurity audit components |
| Vulnerability and config | CC7.1 | A.8.8, A.8.9 | Art. 32(1)(d) | 164.308(a)(8) evaluation | Art. 15 | Cybersecurity audit components |
| Change management / SDLC | CC8.1 | A.8.25–8.32 | Art. 25 | 164.308(a)(8) | Art. 9, 17, Annex IV | — |
| Incident response | CC7.3–CC7.5 | A.5.24–5.28 | Art. 33, 34 | 164.308(a)(6), Subpart D | Art. 73 serious incidents | §1798.82, §1798.150 |
| Business continuity, backup | A1.2, A1.3, CC9.1 | A.5.29, 5.30, A.8.13, 8.14 | Art. 32(1)(b)–(c) | 164.308(a)(7) | Art. 15 resilience | — |
| Vendors and processors | CC9.2 | A.5.19–5.23 | Art. 28, 44–49 | 164.308(b), 164.314(a) | Art. 25 value chain, Art. 26 deployer duties | Regs §7051 contracts |
| Training and awareness | CC1.4, CC2.2 | 7.2, 7.3, A.6.3 | Art. 39(1)(b) | 164.308(a)(5) | Art. 4 AI literacy | Regs on training staff handling requests |
| Transparency and individual rights | P1–P8 (if scoped) | (ISO 27701) | Art. 12–22 | Privacy Rule rights, NPP | Art. 50, 26(11), 86 | Notices, rights, GPC, ADMT notices |
| Internal audit and review | CC4.1, CC4.2 | 9.2, 9.3 | Art. 24(1) review | 164.308(a)(8) | Art. 17, 72 post-market monitoring | Cybersecurity audit |

## Reuse rules

- One artifact may support several rows, but write a separate verdict per framework.
- ISO 27001 certification evidences an ISMS within its scope; it does not prove SOC 2 period operation, HIPAA risk analysis completeness, GDPR lawfulness or AI Act conformity.
- SOC 2 Type II period evidence is usually the richest reusable source for operational controls; check scope boundaries and period against the other framework's needs.
- Legal-only obligations (lawful basis, notices, rights handling, registration, notification to authorities) have no security-framework equivalent. Map them as unmapped residuals.
