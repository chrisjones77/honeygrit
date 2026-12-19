# Framework source pins

QVCH: chrisjones77/skills @ 1c2bcfc0d5031b55dc1d2ce5d19b6ee26d487bb9, qvch/SKILL.md.
Engineering Work and Safety: same repository @ 6986c69ae9ad2f5990b0fedc40cd3261c8d87543, engineering-work-safety/references/framework.md (referenced by QVCH; direct verification pending).
UWH: same repository @ f8195f6d7606edce9ccebaa334a10b8a5132c3d2, unified-work-harness/.
Spec Kit: unresolved; do not install an unpinned latest release.

QVCH and UWH test guidance retrieved at pinned revisions. The UWH package requires Node >=22.13 on POSIX. Upstream documented checks include package inventory, offline attended review, and `node scripts/test_convergence.mjs suite`. Live model tests are outside current scope. Package digest acceptance reference and full upstream interface verification remain pending. Do not assume SHA-1-only upstream tooling works in a SHA-256 target checkout.

Hosted bootstrap evidence: https://github.com/chrisjones77/honeygrit/actions/runs/50484315445 (structural positive and negative checks passed; not framework conformance).
