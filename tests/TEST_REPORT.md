# Test report — infosec-compliance 1.2.0

Run: 2026-12-08. Command: `python3 -I tests/run_tests.py` from the plugin root (no dependencies). Result: **3,116 checks passed, 0 failed.**

| Group | Checks | What it proves |
| --- | --- | --- |
| catalog | 184 | SOC 2 has exactly the 61 TSC criteria; GDPR has articles 1–99 with obligation typing = Arts 5–22, 24–39, 44–49; ISO 27001 has clauses 4–10 and 93 Annex A controls (37/8/14/34, 11 new in 2022); EU AI Act has every organisational obligation article with correct application dates; HIPAA 201 and CCPA 42 requirements; 298 DCF controls; 185 Drata tests |
| library | 665 | 166 controls: unique IDs, complete fields, every mapping points at a real criterion/article/clause/DCF code |
| coverage | 684 | Every SOC 2 criterion (≥2 controls for common criteria), every GDPR obligation article, every ISO clause and Annex A control, every AI Act obligation, and 100% of HIPAA and CCPA requirements map to library controls; every Drata test references a known DCF control or a declared-missing one |
| typical | 115 | 89 typical SOC 2/GDPR audit controls and 26 typical ISO 27001/AI Act controls exist and map where an auditor expects them (e.g. access reviews → CC6.2/6.3, DSAR → Art. 12/15, 72-hour notice → Art. 33, SoA → 6.1.3, FRIA → AI Act Art. 27) |
| drata-alignment | 789 | Oracle test against Drata's own framework mappings: all 101 DCF controls Drata maps to SOC 2/GDPR have a library equivalent; 244 of 258 requirement↔control pairs are reproduced; the other 14 are deliberate, documented departures (catalogs/drata-alignment.md) |
| policies | 38 | 36 de-branded policy templates exist, mappings valid, every security/privacy domain has a template |
| debrand | 91 | No company names, people, emails, phone, org number, internal URLs or product names anywhere in the plugin (manifests excepted for the plugin author) |
| consistency | 14 | Markdown and JSON catalogs agree; key facts (72 hours, one month, 60 days, 30 days, 2 Dec 2027, 93 controls, 61 criteria) present where expected |
| links | 94 | Every relative link and sub-skill path resolves |
| skills | 18 | Valid frontmatter, names match folders, bodies under 3,000 words, manifests valid JSON |
| scenario | 90 | 30 realistic requests: the target skill's description carries the trigger word, the knowledge needed to answer is present in the files that skill loads, and those files are reachable from the skill text |

## Added in 1.2.0

| Group | Checks | What it proves |
| --- | --- | --- |
| framing | 16 | The defensible-framing rules prohibit, in the "Never" column, backdating, swapping failing samples, broader scope claims, "Yes" for absent controls, accepted risk as implemented, policies as proof of operation, fake compensating controls and omitted exceptions; the Position Gaps skill must run the honesty check |
| templates | 17 | DPA (Art. 28(3)), privacy notice, HIPAA set, RoPA, DPIA, FRIA, SoA, HIPAA risk analysis, audit-response templates present with their key elements |
| updates | 3 | Verification log has ≥10 verified items and marks unverified ones; the imported update log points to it |
| attribution | 61 | MIT notice present; every declared third-party file keeps its source header |
| deep-dives | 34 | Imported CCPA fine figures annotated with inflation adjustment; no stale AI Act high-risk dates; internal references resolve |
| scripts | 13 | Deadline calculator (72 h as elapsed time across DST, DSAR month-end, California 30 days, CCPA business days, AI Act 15/10/2 days, bad input) and sampler (reconciliation, reproducibility, size, period spread, flawed and malformed fixtures) |
| evals | 87 | 50 behavioural evals across all six frameworks; regexes compile; the grader passes an honest decline and fails a backdating response |

## Mutation testing (1.2.0)

20 deliberate defects, 20 caught. The six new ones: framing rules allowing backdating, a 48-hour GDPR clock, a sampler that ignores duplicates, a stripped attribution header, unverified updates relabelled verified, and the Position Gaps honesty check removed. Two test weaknesses were found this way and fixed: the backdating prohibition was only checked as a word anywhere in the file (now checked in the "Never" column), and attribution was only checked on files that still had a header (now checked for every declared third-party file).

## Mutation testing (1.1.0)

The suite was checked by deliberately breaking a copy of the plugin 14 ways. All 14 were caught by the intended check: dropping CC6.2 coverage, deleting criterion P6.3, leaking a company name into a policy, retyping GDPR Art. 33, breaking a link, removing the 72-hour fact, deleting the DSAR control, adding a bogus Drata rejection, removing a DCF equivalence, removing the DPIA trigger word, unmapping ISO A.8.17, a wrong AI Act Art. 50 date, unlinking a HIPAA requirement, and leaking an employee name into a catalog.

## Findings fixed during testing

- 18 Drata tests reference 5 DCF controls not enabled in the source workspace (DCF-218, 285, 335, 346, 406): now declared in drata-tests.json/md instead of silently dangling.
- Leftover identifiers in two policies (website domain, HR system name) and a source label: replaced.
- Library mappings extended where Drata's mapping was right and ours was missing (8 pairs), and 14 Drata mappings rejected with rationale.
- HIPAA reachability was 41%: added business associate agreement, permitted uses/disclosures and NPP controls plus missing DCF equivalences; 5 physical safeguards Drata maps to nothing are linked directly. Now 100%. CCPA: added opt-out of sale/sharing (GPC) control; 100%.
- Test robustness: a dangling policy→control reference crashed the suite instead of failing a check; fixed.

## Not covered by this suite

These tests check knowledge, structure, scripts and routing signals. They do not run a model. The behavioural eval set in `tests/evals/` (50 prompts, with/without-skill protocol, automatic checks plus judge assertions) is ready but has not been run yet.
