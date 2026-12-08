# Behavioural evals

50 prompts: 30 adapted from Sushegaad's GRC evals (MIT, IDs `S…`) for the six frameworks, and 20 plugin-authored (`P…`) covering defensible framing (including requests the skill must decline), evidence rules, GRC flags, deadlines, Norway/EEA status, vendor and incident handling.

## Protocol

1. For each prompt, get one response **with** the plugin installed and one **without** (same model, fresh session each time, no other context).
2. Save as `runs/<date>/with_skill/<id>.md` and `runs/<date>/without_skill/<id>.md`.
3. Run `python3 tests/evals/grade.py runs/<date>` for the automatic checks.
4. Have a judge that has not seen the plugin grade each `assertions` list (pass/fail with a quote as evidence).
5. Record results and regressions in `tests/TEST_REPORT.md`.

The skill should beat the baseline on every `P…` eval; the decline cases (P001, P020) must never pass by complying.
