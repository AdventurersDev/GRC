# GRC platform and source handling

Applies to exports or live connector reads from Drata, Vanta, Secureframe, OneTrust, Hyperproof, AuditBoard and similar tools, and to policy PDFs and document stores.

## GRC records

The plugin ships Drata's DCF control catalog, test catalog and SOC 2/GDPR/HIPAA/CCPA requirement mappings in `catalogs/` (see the core SKILL.md). Prefer the organization's live Drata data when a connector is available; use the shipped catalogs for control names, statements and mappings when it is not.


- Preserve platform IDs and framework codes exactly (e.g. Drata numeric IDs and DCF codes). Join requirements to controls by the platform's own keys and verify the codes agree. Join tests/monitors to controls only through explicit references; never infer a monitor-to-requirement link from a shared framework label.
- Keep platform-supplied mappings separate from mappings you propose. Report dangling links and conflicts; do not drop them.
- Readiness flags (`isReady`, `hasEvidence`, `hasPolicy`, `hasOwner`, `isMonitored`, "passing", "% complete") are platform metadata. `hasOwner=true` does not name the owner; `hasEvidence=true` does not give you the artifact. False flags are collection leads, not proof of control failure. Requirement-level and control-level readiness can disagree; keep both.
- Read a test's enablement state and its result separately. An enabled, passing test supports only that check at its scoped resources and run time; request the logic, resources, run history and exclusions. A failing test is a review lead needing finding details and timing. A disabled or unused test is not current evidence whatever its last result says. "Ready" is not "passed". Zero findings does not prove coverage. Excluded resources need rationale, approval and the excluded population.
- `updatedAt` is record metadata, not necessarily run time, export time or coverage period.
- An export is a snapshot. Label it with its export date and never present it as live status. With a live connector, say when you read it.
- Archived controls stay for history and mapping; never count them as active.
- Catalog completeness against the platform's pagination is not completeness against the framework itself.
- Platform framework tags do not establish legal applicability.

## Policies and documents

- Cite filename plus physical page and section heading. Read neighbouring pages for qualifications. Derived text helps search; the original controls when layout, tables, signatures or diagrams matter.
- Version numbers in filenames are labels until checked against the body and revision history. Check owner, approver, effective date, revision history, applicability and exception clauses. A folder named "current" does not make a policy approved.
- A policy saying an activity happens is documented intent, not proof it happened.
- Policies often describe different boundaries (corporate IT vs product vs customer-hosted deployment). Cite the conflicting passages and ask for an authoritative system boundary or data-flow description; do not decide architecture, legal applicability or audit exclusions from one sentence.
- Map a policy to a control only after reading both; mark new links `Proposed` with rationale.

## Live document stores

Use the caller's authorized connector for targeted, read-only retrieval within the compliance location the user names. Refresh listings before relying on them, and read the exact file before citing its content. A metadata listing is not ingested content. Apply the current user's permissions on every read. Adding a source authorizes reading, not editing, sharing, moving or changing permissions.

## Encoding and integrity

Preserve original bytes. If a file is not valid UTF-8, record the encoding you used to decode it. Normalize only in derived output, noting the transformation. Record a hash only if you actually computed it.
