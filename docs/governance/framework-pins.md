# Framework source pins

QVCH: chrisjones77/skills @ 1c2bcfc0d5031b55dc1d2ce5d19b6ee26d487bb9, qvch/SKILL.md.
Engineering Work and Safety: same repository @ 6986c69ae9ad2f5990b0fedc40cd3261c8d87543, engineering-work-safety/references/framework.md (referenced by QVCH; direct verification pending).
UWH: same repository @ 63a3cf6855fd97a4a5136a7f872877e6dd73df08, unified-work-harness/.
Spec Kit: unresolved; do not install an unpinned latest release.

QVCH and UWH test guidance retrieved at pinned revisions. The UWH package requires Node >=22.13 on POSIX. Upstream documented checks include package inventory, offline attended review, and `node scripts/test_convergence.mjs suite`. Live model tests are outside current scope. UWH scoped corrective acceptance: UWH-CA-058-ACCEPT-01; package SHA-256 `a73140e202f876258a1f4419cb824747ae814ecc1f0cb0b45a2b2a5627dc9a25`; bundle SHA-256 `b9a15200f59863b114123af26ba3f00cfdc232a524e9bda12ac3be90b7cc74e9`. Post-merge equivalence: https://github.com/chrisjones77/honeygrit/actions/runs/50491708448. Downstream adoption accepted under HG-UWH-ADOPT-001 and merged in PR #4 at `844c7673d52b5e7d4363fc8b4b6c0b4b4a4f9b1d627dee9fb62acb4cabb7ab4a`; post-merge regression passed (runs 50492073724, 50492073657, 50492073735, 50492073638); see [closure record](uwh-ca-058-closure.md). real-worker SHA-256 qualification and full upstream interface verification remain pending. Do not assume SHA-1-only upstream tooling works in a SHA-256 target checkout.

Hosted bootstrap evidence: https://github.com/chrisjones77/honeygrit/actions/runs/50484315445 (structural positive and negative checks passed; not framework conformance).
