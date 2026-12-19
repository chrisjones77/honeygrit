# Integrated engineering governance

Status: proposed baseline; framework installation and executable enforcement remain pending.

## Authority
QVCH selects purpose, UWH binds scope and authority, Spec Kit defines requirements and implementation artifacts. None independently authorizes external effects. Orient at 0x0; select one primary 0x1–0xF mode and at most two companion lenses. Completion is not acceptance.

## Lifecycle gates
| Gate | Required evidence | Hook surface |
|---|---|---|
| Intake | Purpose, scope, effect ceiling | Agent entry / UWH admission |
| Specify | Requirements and acceptance criteria | Spec Kit post-specify |
| Clarify | Resolved material ambiguities | Spec Kit pre-plan |
| Plan | Architecture and safety invariants | Spec Kit post-plan |
| Tasks | Requirement-to-task mapping | Spec Kit post-tasks |
| Implement | Verified isolated workspace and writer | Spec Kit pre-implement / UWH |
| Verify | Actual test results, exact revision | Local pre-push and CI |
| Review | Independent disposition | PR review |
| Release | Separate explicit authorization and containment evidence | Manual gate; no automatic deployment |

Hook names above describe intended integration points, not verified native extension APIs. Resolve installed Spec Kit version and supported extension interfaces before wiring adapters. Use one shared verifier for local and CI checks; do not represent bypassable local hooks as security boundaries.

## Evidence
Record exact Git object IDs without assuming SHA-1 length; HONEYGRIT uses SHA-256 Git objects. Use SHA-256 manifests for artifacts, with provenance, test command, result and review state. Never fabricate receipts. Keep sensitive evidence outside public Git.

## Containment
No physical OT, real credentials, production connectivity, captured malware execution or automated deployment. Offline tests only until a separately reviewed safety case and owner authorization.

## Source alignment
Portable QVCH reference: https://github.com/chrisjones77/skills/blob/1c2bcfc0d5031b55dc1d2ce5d19b6ee26d487bb9/qvch/SKILL.md (pin observed in existing project overlay; portable source not yet independently verified). UWH and Spec Kit versions and interfaces must be resolved before implementation.
