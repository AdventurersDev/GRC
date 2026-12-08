<!-- Rendered from the JSON file of the same name next to this file. Keep both in sync; tests/run_tests.py checks that they agree. -->
# Alignment with Drata framework mappings

Where this plugin's control library deliberately does not follow a Drata framework mapping. Every other Drata SOC 2 and GDPR requirement-to-DCF mapping is reproduced by an equivalent library control (checked by tests/run_tests.py, group 'drata-alignment').

| Framework | Requirement | Drata DCF | Library control | Why the library differs |
|---|---|---|---|---|
| SOC2 | CC1.2 | DCF-19 | VUL-02 | A penetration test is a monitoring activity (CC4.1/CC7.1). It does not show board independence or oversight; use GOV-03 board minutes for CC1.2. |
| SOC2 | CC3.1 | DCF-19 | VUL-02 | Pen test results inform risk identification (CC3.2) but do not specify objectives; CC3.1 is met by documented objectives (GOV-05, COM-01). |
| SOC2 | CC3.4 | DCF-19 | VUL-02 | An annual pen test is calendar-driven, not a change-impact assessment. Use RSK-04 for CC3.4; a pen test after a major change can be cited as supporting evidence. |
| SOC2 | CC5.1 | DCF-19 | VUL-02 | Control selection is evidenced by the risk-to-control mapping (RSK-01/RSK-02, ACC-09), not by a test of controls. |
| SOC2 | CC4.1 | DCF-56 | VND-04 | Signed vendor agreements are design evidence; ongoing evaluation of vendors is VND-03 (annual compliance review), which maps to CC4.1. |
| SOC2 | CC4.2 | DCF-56 | VND-04 | Agreements do not communicate internal-control deficiencies; deficiency handling is GOV-08 and RSK-02. |
| GDPR | 8 | DCF-115 | PRV-03 | Art. 8 concerns verifying parental authorisation for children's consent; that is PRV-04 (consent management incl. age-gating), not notice content. |
| GDPR | 25 | DCF-65 | PRV-03 | Publishing a privacy notice is transparency (Arts. 12-14), not data protection by design or default; Art. 25 is PRV-11 and PRV-12. |
| GDPR | 25 | DCF-115 | PRV-03 | Same as DCF-65: notice content does not evidence privacy by design or default. |
| GDPR | 28 | DCF-531 | PRV-23 | A recipient register supports Arts. 15 and 19; processor contract obligations under Art. 28 are VND-05 and PRV-17. |
| GDPR | 29 | DCF-531 | PRV-23 | Art. 29 (processing only on instructions) is evidenced by access restrictions and confidentiality terms (ACC-05, ACC-09, HR-02), not a disclosure register. |
| GDPR | 28 | DCF-535 | GOV-09 | Drata's broad 'organizational context' control is split here: processor duties are VND-05/PRV-17. |
| GDPR | 36 | DCF-535 | GOV-09 | Prior consultation is a DPIA outcome (PRV-10), not part of program scope. |
| GDPR | 47 | DCF-535 | GOV-09 | Binding corporate rules are a transfer mechanism handled by PRV-15. |
