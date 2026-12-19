# Framework source pins

QVCH: chrisjones77/skills @ 1c2bcfc0d5031b55dc1d2ce5d19b6ee26d487bb9, qvch/SKILL.md.
Engineering Work and Safety: same repository @ 6986c69ae9ad2f5990b0fedc40cd3261c8d87543, engineering-work-safety/references/framework.md (referenced by QVCH; direct source inspection completed under HG-Q03-ASSESS-ACCEPT-001; executable conformance pending).
UWH: same repository @ 63a3cf6855fd97a4a5136a7f872877e6dd73df08, unified-work-harness/.
Spec Kit accepted adoption (HG-Q02-ADOPT-001; PR #12 merged, post-merge regression passed): skills @ b55af441c54b484b26813c8b49341dd373e1d16f, speckit-installer/, package SHA-256 `f1642bffd8e3a67adf1a1b75dfbc38392a06618d7da330f9e3afea2c69911c70`; upstream SK-INSTALL-Q02-ACCEPT-001. Spec Kit v1.3.0 @ 34a0d388eac671d656eb05b125ad3ed6056168ed. See [adoption record](spec-kit-adoption.md). Do not install an unpinned latest release.

QVCH and UWH test guidance retrieved at pinned revisions. The UWH package requires Node >=22.13 on POSIX. Upstream documented checks include package inventory, offline attended review, and `node scripts/test_convergence.mjs suite`. Live model tests are outside current scope. UWH scoped corrective acceptance: UWH-CA-058-ACCEPT-01; package SHA-256 `a73140e202f876258a1f4419cb824747ae814ecc1f0cb0b45a2b2a5627dc9a25`; bundle SHA-256 `b9a15200f59863b114123af26ba3f00cfdc232a524e9bda12ac3be90b7cc74e9`. Post-merge equivalence: https://github.com/chrisjones77/honeygrit/actions/runs/50491708448. Downstream adoption accepted under HG-UWH-ADOPT-001 and merged in PR #4 at `844c7673d52b5e7d4363fc8b4b6c0b4b4a4f9b1d627dee9fb62acb4cabb7ab4a`; post-merge regression passed (runs 50492073724, 50492073657, 50492073735, 50492073638); see [closure record](uwh-ca-058-closure.md). Real-worker SHA-256 qualification and executable interface conformance remain pending. See [Q-03 assessment](q03-interface-assessment.md). Do not assume SHA-1-only upstream tooling works in a SHA-256 target checkout.

Hosted bootstrap evidence: https://github.com/chrisjones77/honeygrit/actions/runs/50484315445 (structural positive and negative checks passed; not framework conformance).

## Q-05 assessment reference

[Q-05 shared verifier architecture and reuse assessment](q05-shared-verifier-assessment.md) records HG-Q05-ASSESS-ACCEPT-001 and HG-Q05-DOC-REC-ACCEPT-001. All existing framework and package identities remain unchanged; the Spec Kit–4H adapter remains accepted upstream but unadopted. Static inspection is not executable qualification. The independent recorder source-verification hold (AH-02), all substantive Q-05 holds and all prior framework and Q-03 limitations remain applicable. Issue #9 remains open; no implementation, adoption or release authority follows.

## Q-04 assessment reference

[Q-04 native host enforcement architecture assessment](q04-host-enforcement-assessment.md) records HG-Q04-ASSESS-ACCEPT-001 (G1 only). All accepted framework and package identities remain unchanged; the Codex and Claude Code assessment references are not adopted dependencies or installed-runtime identities. All fourteen Q-04 holds, substantive Q-05 holds (including independent recorder source verification), and prior framework limitations remain applicable. Issue #8 remains open; no implementation, executable qualification, adoption or release authority follows.
