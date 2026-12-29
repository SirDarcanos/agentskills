# Security and privacy compliance review

Read this entire guide before inspecting the change, including areas that seem unrelated. Follow the [complete-read rule](../report.md#complete-read-rule). Ask: which security and privacy commitments apply, and what authorized existing evidence shows whether each was met? A passing functional check alone may not demonstrate compliance. This assignment does not authorize vulnerability discovery, active testing, new service calls, access to private data or changes to the target.

## Establish what applies

Identify the approved scope, applicable project policies, privacy commitments, data classifications and any standards the project has adopted. Record the relevant version and requirement, including approved exceptions and their scope. Do not turn a suggested practice into a binding requirement. If material policy is missing or conflicting, name the gap and its owner.

## Account for each area

Read every row before deciding applicability. These areas are a minimum for consideration, not a closed list of requirements. Include additional documented obligations relevant to the change. For each area, identify the affected behavior, applicable rule and supporting evidence, or give a scope-based reason it does not apply. Group areas only when the same rationale covers each named area.

| Area | Compare documented expectations with existing evidence |
| --- | --- |
| Authentication and sessions | Approved identity and session lifecycle requirements; existing acceptance results for the affected workflows. |
| Authorization and access | Approved roles, resource ownership and separation requirements; existing access-control test reports for those roles and resources. |
| Input and output handling | Agreed data formats, validation responsibilities and presentation rules; existing contract and rendering checks. |
| Privacy and data protection | Allowed purposes, consent, collection, retention, deletion and sharing commitments; data-flow records and existing privacy checks. |
| Secrets and credentials | Required ownership, storage, lifecycle and redaction practices; approved configuration documentation and sanitized compliance results. Do not request or reproduce secret values. |
| Cryptography | Applicable protection and key-management policies; approved component declarations and existing compliance attestations. |
| Files and storage | Permitted storage locations, access, retention and disposal rules; storage policy records and existing lifecycle checks. |
| Network and external services | Approved service providers, data destinations, disclosure boundaries and transport requirements; integration records and existing approvals. |
| Dependencies and supply chain | Approved source, version, provenance and release requirements; dependency manifests and existing verification records. |
| Logging and error handling | Required audit events, redaction, retention and user-visible error policies; sanitized test outputs or approved reports. |
| Infrastructure and configuration | Required deployment environments and configuration baselines; current configuration attestations and change approvals. |
| Verification and regression coverage | Required checks, covered environments, exceptions and sign-offs; actual check results for the reviewed revision. |

## Evaluate the evidence

For each applicable obligation, cite the source and identify the existing check results or other approved evidence, its revision, scope and limitations. One result can support several obligations when it demonstrates each one. Identify the specific missing evidence rather than requesting a new test per checklist row. Preserve any requirement for separate checks or sign-offs. Distinguish a documented requirement from proof it was met. Report supported compliance, demonstrated deviation or insufficient evidence. A missing result is not proof of failure; an unrelated passing check is not proof of compliance. Do not include sensitive raw records in the report.

## Return the assessment

Use the shared [finding format](../report.md#findings). Explain the practical effect of confirmed deviations and name the evidence or decision needed for unresolved obligations. Missing material policy or evidence blocks clearance. If nothing applies, return the reviewed scope, the policy basis and the reasons for that conclusion. Never omit this assignment solely because the change appears low risk.
