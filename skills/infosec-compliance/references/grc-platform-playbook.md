# GRC platform playbook

Use this when a GRC platform connector is connected (Drata, Vanta, Secureframe, OneTrust, Hyperproof, AuditBoard or similar). Tool names differ by platform; the Drata connector names below are examples of the read operations, not a requirement. Find the platform's equivalent read operation, and if there is none, fall back to an export or upload. Rules for interpreting what the reads return are in [GRC sources](grc-sources.md); this file says which reads to make for each task.

## Read-only by default

Every task here uses reads. Do not create or update controls, tests, evidence, tickets, risks, vendors or personnel records, exclude resources, or change statuses unless the user asks for that specific write in the same request. Ask for it by name and say what will change.

## Reads by task

| Task | Reads to make | Drata example operations |
| --- | --- | --- |
| Confirm workspace and scope | Company or workspace identity, framework list, workspace selection | `getCompany`, `listWorkspaces` |
| Readiness across a framework | Requirements with their mapped controls, control readiness flags, active (non-archived) controls only | `listRequirements`, `searchControls` |
| Control detail for an assessment | Control statement, owner, linked tests, linked evidence, linked policies | `searchControls`, `listControlTickets`, `listEvidence` |
| Test and monitor status | Test definition and enablement, run history, findings for the period, exclusions | `searchMonitoringTests`, `getMonitoringTestFindings`, `listMonitoringTestTickets` |
| Evidence evaluation | Evidence record, its artifacts, upload date, period it covers | `getEvidence`, `listEvidenceArtifacts` |
| Policy status | Policy records, version, approval state, owner, next review | `listPolicies`, `searchPolicies` |
| Vendor and subprocessor review | Vendor record, security reviews, vendor documents | `getVendor`, `listVendorSecurityReviews`, `listVendorDocuments` |
| Risk and treatment | Risk registers and risk entries, linked controls, treatment status | `listRiskRegisters`, `searchRisks` |
| Open work | Tasks, upcoming tasks, control tickets | `listTasks`, `listUpcomingTasks` |
| People and access evidence | Personnel, groups, compliance status of personnel and devices | `listPersonnel`, `searchPersonnelCompliance`, `searchDeviceCompliance` |

## Method

1. **Scope the read.** Pass the framework, workspace and the narrowest filter the task needs. Use search or filtered list operations before paging through everything.
2. **Page completely or say you did not.** Record the total count and how many pages you read. A partial read is a partial answer; state it.
3. **Keep the platform's keys.** Carry control codes, requirement IDs and test IDs exactly as returned. Join records only through explicit references.
4. **Read the detail for anything you will conclude on.** A list row is a lead. Read the record, its linked evidence and its test result before saying a control is supported.
5. **Mark the snapshot.** Record the read time, the workspace, and whether the data is live or from an export. Platform state can change between reads.
6. **Cite the record.** Use the record's ID, title and, for evidence, the artifact name and its upload or period date.

## Common pitfalls

- A "ready" or "passing" flag is platform metadata. Read the evidence and the test definition behind it before relying on it.
- An enabled test with zero findings shows only what it scoped. Check the resources and run date.
- Excluded resources and excluded personnel are scope decisions. Report them with the rationale on record, and never count them as covered.
- Archived controls and disabled tests are not current. Keep them for history only.
- Evidence uploaded today does not prove operation in a past period. Check the period the artifact covers.
- A platform's framework tag is not a legal applicability decision.

## When no platform is connected

Ask for the export (CSV, PDF or JSON from the platform), or for the specific records. Label the output as coming from that export and its date. The shipped catalogs in `catalogs/` give control names, statements and mappings, but they do not show the organization's own status.
</content>
