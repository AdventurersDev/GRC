---
name: compliance-incident-breach
description: Support security incident and personal-data breach handling - classify the incident, decide which notifications are required under GDPR, HIPAA, CCPA/California breach law, EU AI Act serious-incident rules and customer contracts, compute deadlines, draft notices and the incident record, and capture SOC 2 / ISO 27001 incident evidence. Use for "we had a breach", "do we need to notify", a suspicious event under investigation, or a post-incident review.
---

# Incident & Breach

Read from `../infosec-compliance/references/`: shared-workflow.md, organization-context.md, the framework files in scope (gdpr.md, hipaa.md, ccpa.md, eu-ai-act.md for notification rules; soc2.md, iso27001.md for evidence). Read the organization's incident response plan and breach notification policy first and follow their roles and escalation paths. If none exists, use `../infosec-compliance/policies/incidentresponseplan.md` and `../infosec-compliance/policies/breachnotificationpolicy.md` as templates, and controls INC-01–INC-08 and AI-09 from `../infosec-compliance/catalogs/control-library.md`.

## In a live incident

Lead with the deadlines. Within the first reply, give: what is known, the earliest notification clock that may be running and its due time (with timezone), and the next three actions. Then fill in detail. Recommend involving counsel and the incident lead named in the organization's plan; do not hold back the analysis while waiting.

Compute every deadline with `python3 -I scripts/deadlines.py --event <event> --start <awareness time> --tz <zone>` from the plugin root, the folder that holds `scripts/` beside this skill's `skills/` folder. That is the plugin's install folder, not the user's workspace; if it cannot be found, say so and ask for the path (events: gdpr-breach, hipaa-breach, hipaa-ba-breach, ca-breach, ai-act-serious-incident; `--list` shows all) and quote the output. For Norwegian controllers, notify Datatilsynet (see `../infosec-compliance/references/national/norway.md`).

## Procedure

1. **Facts:** what happened, when it started, when it was detected, when the organization became aware (this starts most clocks), systems and data affected, number and location of individuals, whether data was encrypted and whether keys were exposed, containment status. Mark each fact Confirmed/Assertion/Unknown with source.
2. **Classify:** security incident vs personal-data breach vs breach of unsecured PHI vs California-law breach vs AI Act serious incident. One event can be several.
3. **Determine roles:** controller or processor (GDPR), covered entity or business associate (HIPAA), data owner or service holding data (California), provider or deployer (AI Act).
4. **Notification matrix** (verify each against the framework reference and, for anything that drives a filing, the primary source):

| Regime | Who is notified | Deadline | Threshold |
| --- | --- | --- | --- |
| GDPR Art. 33 | Lead supervisory authority | Within 72 hours of awareness; reasons if late | Unless unlikely to result in risk |
| GDPR Art. 34 | Data subjects | Without undue delay | High risk (exceptions in Art. 34(3)) |
| GDPR Art. 33(2) | Processor → controller | Without undue delay | Any personal-data breach |
| HIPAA 164.404–408 | Individuals; HHS; media | Individuals ≤60 days from discovery; HHS same time if 500+, else annual log; media if 500+ in a state | Unsecured PHI unless low probability of compromise (4-factor assessment) |
| HIPAA 164.410 | BA → covered entity | ≤60 days from discovery (BAA may be shorter) | Breach of unsecured PHI |
| California §1798.82 | Residents; Attorney General | Residents within 30 calendar days of discovery/notification; AG within 15 days after if 500+ residents | Unencrypted PI or encrypted with compromised key |
| EU AI Act Art. 73 | Market surveillance authority (provider) | Immediately once causal link likely; ≤15 days; ≤2 days widespread/critical infrastructure; ≤10 days death | Serious incident involving a high-risk AI system |
| Contracts | Customers, partners | Per DPA/BAA/MSA | Per contract |
| Other | Other US states, sector regulators (e.g. NIS2, DORA), insurers, law enforcement | Varies | Flag for counsel |

5. **Draft:** incident record (`ORG-INC-###`), timeline, notification decision log with reasons for each notify/not-notify call, and draft notices containing the content each regime requires. Mark drafts as drafts; never send.
6. **Evidence for audits:** the incident ticket, timeline, communications, decision log, root cause, corrective actions and lessons learned support SOC 2 CC7.3–CC7.5 and ISO 27001 A.5.24–5.28. Record exceptions honestly; a well-handled incident is still an incident.

## Rules

- Document a decision not to notify with its reasoning; GDPR Art. 33(5) requires recording all breaches.
- Do not speculate about attackers or blame individuals in records. Separate facts from hypotheses.
- Do not minimize scope to avoid a threshold. When the count is uncertain, plan for the higher threshold and state the uncertainty.

Deliver: the deadline summary first, then the notification matrix filled for this incident, the incident record, draft notices and open questions.
