# Audit response templates

Plugin-authored. Use with `references/defensible-framing.md`. Every bracketed fact needs a source; approvals stay `Pending` until real.

## Management response to an exception (SOC 2 section 5, ISO corrective action, internal audit)

> **Exception:** [Exact deviation as stated by the auditor, e.g. "For 1 of 25 sampled changes, approval prior to deployment was not evidenced."]
>
> **Management response:** Management agrees with the observation. [Cause, if analysed: "The change was deployed during an incident using the emergency path, and the retrospective approval step was not recorded."] [Impact: "Management reviewed the change on [date]; it was appropriate and caused no adverse effect. A review of all [N] emergency changes in the period found no other instance."] [Correction: "Retrospective approval was recorded on [date]."] [Prevention: "Since [date], the deployment pipeline blocks emergency merges until a reviewer approves within 24 hours, and open items are reported weekly."] Owner: [role]. Effective from: [date]. Effectiveness will be demonstrated by [evidence].

## Compensating control statement

| Field | Content |
| --- | --- |
| Requirement / original control | [e.g. CC6.3 / ACC-09 segregation of duties] |
| Why the original control is not fully in place | [e.g. two-person engineering team] |
| Risk the original control addresses | [e.g. unauthorised or unreviewed production change] |
| Compensating control | [e.g. all production deploys logged and reviewed weekly by the CEO; alerts on direct production access] |
| How it addresses the same risk | [detection within 7 days; deploys traceable to tickets] |
| Evidence and frequency | [weekly review log, alert configuration] |
| Residual risk and acceptance | [rating; approver; review date] |

## Risk acceptance record

Risk ID and description · requirement(s) affected · reason for acceptance · residual rating (method) · conditions and interim measures · approver (name/role with authority) · approval date and source · expiry / review date · status. A risk acceptance never marks the control as implemented.

## Position statement per requirement

| Requirement | Status | What is in place (evidence) | Limitation (quantified, dated) | Response (owner, date) |
| --- | --- | --- | --- | --- |
| [ID] | Implemented / Partially implemented / Planned / Not applicable (approved) / Risk accepted | | | |

## Security questionnaire answer

> **[Question]** — **Partially.** [Accurate current state in one or two sentences.] [Interim or compensating measure.] [Target date for full implementation.] Supporting documentation available under NDA.

Never answer "Yes" for a control that is planned, partial or not operating. "N/A" needs a reason the customer can verify.

## Auditor / certification-body cover note

Scope and period this evidence set covers · items provided (index) · known limitations disclosed up front (missing items, late items, exceptions already identified) · remediation in progress · contact for follow-up.
