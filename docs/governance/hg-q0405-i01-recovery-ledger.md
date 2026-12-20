# HG-Q0405-I01 · Reconciled engineering ledger

**STOPPED by owner direction. Independent review pending.** This preservation record supplements the [stand-down audit](hg-q0405-i01-standdown.md). Only documentation and private archival were authorized. All holds, limitations, stop conditions and existing dispositions survive. No rollback, G8, REC-02, implementation, test, replay, provider, workflow dispatch, publication of candidates, adoption or deployment is authorized. A historical “Next” or handoff prompt cannot resume work.

## Evidence and authority

- Honeygrit documentation base (Git SHA-256) `f712a4e50c41601786bc3775fc152f905b872ac9c4518cde2fdd782f74e97303`.
- Stand-down commit `4dc138b04f0f1eb5581e8a380b9bc5f06416f3ee41c8822e8199b9d76518dea2`, Git blob `35494959790b095aff55d87aea22e09283e031bc093211ac613678615570ceb8`.
- [Upstream skills](https://github.com/chrisjones77/skills/tree/b55af441c54b484b26813c8b49341dd373e1d16f) base (Git SHA-1) `b55af441c54b484b26813c8b49341dd373e1d16f`.
- [Q04](q04-host-enforcement-assessment.md), [Q05](q05-shared-verifier-assessment.md), [framework pins](framework-pins.md), [integration](integration.md), [upstream ownership](upstream-first-harness-tooling.md) and [closure](uwh-ca-058-closure.md) remain governing. QVCH 0xB verification, UWH scope limited to evidence, Spec Kit acceptance gates unchanged. No independent certification or fresh CI results.

Page references identify private PDF captures. C1 is Design ICS Honeypot (1,077 pages), C2 is Continue Design ICS Honeypot (275), C3 is Continue Static Review (23). The captures document displayed conversations. They cannot authenticate every underlying tool event or prove transcript completeness. Owner messages control authority. Assistant reports are historical claims unless separately verified. The tables below summarize source meanings and do not amend their wording.

## Chronological decisions

| Record | Evidence and disposition |
|---|---|
| C1 1–67 | Dedicated SHA-256 project, QVCH/UWH and Spec Kit exemplar. Zeta excluded. Synthetic, isolated scope. |
| C1 103–139 | UWH-CA-058 scoped acceptance p.116, separate merge p.118, downstream HG-UWH-ADOPT-001 p.130. Real-worker limits remain. |
| C1 168–304 | Upstream-first policy, skills PR 61 and Honeygrit PR 11. SK-4H architecture p.208 and upstream implementation p.302 accepted. Adapter adoption remains withheld. |
| C1 305–472 | Installer acceptance p.397, scoped downstream authorization p.407, acceptance p.452 and Q02 closure p.463. Preserve upstream and downstream residual limits. |
| C1 473–604 | Q03 assessment accepted p.545, documentation merge authorized p.578, issue 7 closure p.591 within assessment scope only. |
| C1 605–856 | Q05-06 interrupted p.706. F58–F68 reconstructed with provenance limits pp.719–749. Owner acceptance pp.771, 790. Documentation disposition pp.834–847. |
| C1 857–1056 | Q04 architecture accepted p.986, documentation acceptance and merge pp.1045–1056. All 294 register entries retained. No executable criteria newly satisfied. |
| C1 1064–1077 | I01 identity and applicability, I02 policy and results, I03 native adapters, I04 isolated qualification alongside development. Read-only reuse assessment. |
| C2 27–55 | HG-Q0405-I01-G2-AUTH-001 accepted p.55. RD01–RD04, 20 requirements, 52 cases, isolated upstream implementation restricted to the two subject files and UWH inventory. |
| C2 58–110 | Capability interruptions, decomposition p.63, partial coverage p.65. Owner accepted B-H01 design p.79 including index v2/3, checksum, bounded scanner, native cross-check and conservative extension handling. B5 holds retained. |
| C2 110–166 | C through F isolated work. D2 availability interruption and recorded recovery pp.141–143. F2 is the last likely good interaction, not a clean engineering checkpoint. |
| C2 167–211 | G1 stopped at the three-file boundary. Whole-directory comparison and historical pins were genuine dependencies. Owner accepted HG-Q0405-I01-G2-COMPAT-001 revision 2 p.211, adding only the package verifier and two workflow sources. No execution. |
| C2 212–216 | G5 authored, six hashes p.215. Static review pending. No accepted successor digest, trusted verifier or committed successor. |
| C3 1–7 | Parallel continuation modified workflows before confirming the intended checkpoint. Owner clarified p.2. G6 explicitly reviewed original G5, excluding edits. Authority for the intervening edits remains unresolved. |
| C3 7–23 | Owner authorized read-only G7 design p.7. Prepared, unaccepted, zero of five findings closed. G8 appears only as proposed continuation. |
| C2 217–249 | RECOVERY-001 reconciled the original register. Its historical assessment remains evidence with limitations. |
| C2 250–275 | Owner stopped work p.250, authorized audit recording p.254 and diagnostic amendment pp.267–268. This later authority governs both streams. |

## Genealogy

C1 p.1068 proposed 10 cases. C1 pp.1075–1076 proposed 18. C2 pp.7–8 introduced a distinct 16-case inventory, then added 12 on pp.23–24. C2 pp.33–35 consolidated 28. RD01–RD04 added 24 on pp.50–51. Revision 2 added 20 on pp.206–208. Only the accepted 52 plus 20 count as the 72. **The separate 30-record isolated adapter regression remains mandatory outside this count** (C2 p.209).

| Provisional C1 cases | Later relationship, subject to independent review |
|---|---|
| T01–02, T04–05, T07–08 | 01–02, 04, 03, 25 and 10 respectively. Outcome vocabulary evolved. |
| T03, T06, T09 | Raw positive control, malformed or uppercase encoding and commit-for-index substitution lack clear individual successors. See R01–04 and R09. |
| T10–12 | Merge substitution spans 09, 19, 50–51. Changed verifier maps to 23. Host mismatch 11 is narrower than cross-profile substitution. |
| T13–16 | Applicability basis, unsupported profile, unknown fields and pure input mutation lack established one-to-one dispositions. See R08, R09, R11, R17 and R18. |
| T17–18 | Authority separation 14 and 27. Native regression 12, 28 and COMP obligations. |
| Earlier ten-case proposal | Git-for-raw versus raw-for-Git, staged-for-working-tree versus commit-for-index and missing host versus missing subject are distinct stimuli. Refinement does not itself prove unauthorized scope loss. |

## Original requirements

C2 pp.27–35. References reproduce the initial grouped planning crosswalk. Shared ranges do not establish individual assertions. RD01 adds 29–34, RD02 35–42, RD03 43–47 and RD04 48–52.

| ID | Meaning | Initial links |
|---|---|---|
| R01 | Preserve native domains and encodings | 01–06, 21, 25 |
| R02 | Separate Git objects from raw digests | 01–06, 21, 25 |
| R03 | Validate Git format and object type | 01–06, 21, 25 |
| R04 | Identify staged content independently | 07, 17, 18 |
| R05 | Use explicitly scoped worktree snapshots | 08, 22 |
| R06 | Identify immutable commits | 01–05, 09, 19 |
| R07 | Identify actual merge independently of workflow association | 01–05, 09, 19 |
| R08 | Bind verifier and policy to applicability | 20, 23, 24 |
| R09 | Reject unsupported or ambiguous representations | 10, 13, 18, 22, 25 |
| R10 | Detect material changes | 10, 13, 18, 22, 25 |
| R11 | Preserve host and intended use | 11 |
| R12 | Preserve package identity and membership | 12, 28 |
| R13 | Preserve clean-commit manifest semantics | 15, 16 and native regressions |
| R14 | Preserve evaluator compatibility | 15, 16 and native regressions |
| R15 | Return non-authorizing findings | 14, 27 |
| R16 | No implicit lifecycle transitions | 14, 27 |
| R17 | Preserve provenance and evidence depth | 20, 26 |
| R18 | Bound acquisition and prevent mutation | 22 and preservation observations |
| R19 | Require reassessment after material changes | 07–09, 12, 23, 24, 28 |
| R20 | Maintain upstream ownership | Membership and reviewed source diff |

## Original obligations and static observations

C2 pp.33–35, 50–51, 237–246. Recount of RECOVERY-001 rows gives 16 direct, 28 partial or inherited, 8 gaps. Direct historically meant identifiable source evidence. It never established qualification. The last column records the ledger audit's observations separately. No case is newly qualified.

| ID | Condition | Required result | Static evidence or limitation |
|---|---|---|---|
| I01-01 | Valid SHA-1 commit | Applicable identity | Syntax and bytes only |
| I01-02 | Valid SHA-256 commit | Applicable identity | Same limitation |
| I01-03 | Format and length disagree | Invalid | Explicit assertion |
| I01-04 | Raw digest as Git identity | Invalid | Gap. Generic inequality only |
| I01-05 | Tree as commit | Invalid | Gap. Different valid roles compared |
| I01-06 | Equal values across domains | Non-equivalent | Explicit assertion |
| I01-07 | Staged change, same HEAD | Invalidate prior applicability | Projection change only |
| I01-08 | Worktree change, same index | Invalidate prior applicability | Content detection only |
| I01-09 | Different merge subject | Mismatch | Partial context |
| I01-10 | Required subject absent | Indeterminate | Gap. Invalid input path |
| I01-11 | Host profile differs | Mismatch | Label comparison |
| I01-12 | Package pin changes | Hold dependent finding | Partial dependency evidence |
| I01-13 | Conflicting observations | Indeterminate | Partial conflict fixtures |
| I01-14 | Applicable without permission | No authority | Only unqualified findings |
| I01-15 | Dirty 4H source | Preserve rejection | Inherited |
| I01-16 | Clean draft binding | Preserve behaviour | Inherited |
| I01-17 | Staged deletion with unstaged replacement | Identify staged deletion | Projection subset |
| I01-18 | Unmerged index | Indeterminate | Stage bits and projection |
| I01-19 | Workflow and checkout disagree | Mismatch | HEAD alone insufficient |
| I01-20 | Candidate-controlled verifier | No independent trust | Limitation recorded |
| I01-21 | Cross-domain canonicalization substitution | Invalid | Gap. Native support incomplete |
| I01-22 | Acquisition-time change | Indeterminate or error | Rechecks, incomplete fixture |
| I01-23 | Verifier changes | Reassess | Mismatch only |
| I01-24 | Policy changes | Reassess | Mismatch only |
| I01-25 | Unknown domain | Unsupported | Explicit assertion |
| I01-26 | Digest without provenance | Authenticity unestablished | Partial fixture |
| I01-27 | Verification then implicit transition | No transition | Gap. Lifecycle state unobserved |
| I01-28 | Changed package with old pin | Hold | Supplemental support only |
| I01-29 | Stat cache only | Projection unchanged | Digest comparison lacks admission preconditions |
| I01-30 | Intent to add | Hold | Explicit fixture |
| I01-31 | Sparse or split index | Hold | Extension fixtures |
| I01-32 | Assume unchanged or skip worktree | Hold | Flag fixtures |
| I01-33 | Staged executable bit changes | Identity changes | Projection assertion |
| I01-34 | Acquisition mutates index or object database | Fail | Only index bytes compared |
| I01-35 | Ignored file changes in scope | Identity changes | Git ignore classification unestablished |
| I01-36 | Untracked addition in scope | Identity changes | Present before baseline |
| I01-37 | Outside scope change | Identity unchanged | Explicit fixture |
| I01-38 | Link target changes | Identity changes | Target bytes compared |
| I01-39 | Link outside scope | No traversal | Effect observation incomplete |
| I01-40 | Unsupported path or collision | Hold | Outcome mapping incomplete |
| I01-41 | Concurrent same-length mutation | Hold detected change, no atomicity claim | Gap. No dedicated scenario |
| I01-42 | Resource ceiling exceeded | No positive result | Individual ceilings only |
| I01-43 | Equivalent clones of reviewed repository | Portable commit match | Representation only |
| I01-44 | Different repositories, same commit | Object equality only | Repository IDs compared |
| I01-45 | Remote URL spoofing | Provenance unestablished | Supplied labels only |
| I01-46 | Checkout moves | Reassess local binding | Local inequality only |
| I01-47 | Missing reviewed repository binding | Indeterminate | Gap. Missing field tested as invalid |
| I01-48 | Same tree, different parents | Non-equivalent | Projection assertion |
| I01-49 | Reversed parent order | Context mismatch | Explicit assertion |
| I01-50 | Synthetic versus integrated | No automatic applicability | Classification unverified |
| I01-51 | Workflow metadata disagrees with commit | Mismatch | Gap. Reversed parents reused |
| I01-52 | Unsupported merge strategy | Hold | Unsupported returned, hold unverified |

## Compatibility amendment revision 2

C2 pp.199–211. The original 20 requirements remain binding.

| ID | Meaning |
|---|---|
| CA-01 | Preserve independently referenceable immutable historical revisions, package identities and qualification subjects |
| CA-02 | Establish independent verifier integrity and provenance |
| CA-03 | Verify availability and identity of historical commits, trees and comparison endpoints |
| CA-04 | Hold missing, incomplete, inaccessible or inconsistent history |
| CA-05 | Keep typed package identity distinct from committed source identity |
| CA-06 | Bind qualification evidence to revision, package, verifier, policy and applicable execution context |
| CA-07 | Preserve execution and authority boundaries |
| CA-08 | UWH-only changes confer no installer acquisition, installation, provider or replay authority |
| CA-09 | Preserve exact installer and adapter membership, ordering and bytes |
| CA-10 | Compatibility grants no acceptance, operational applicability, execution, adoption or deployment authority |

| ID | Condition | Required result | CA | Evidence limit |
|---|---|---|---|---|
| COMP-01 | Historical UWH directory | Zero differences | 01 | Synthetic endpoints |
| COMP-02 | Historical mutation | Reject | 01 | Synthetic mismatch |
| COMP-03 | Missing history, commit or tree | Hold | 03,04 | Partial object failures |
| COMP-04 | Exact three-file UWH delta | Structurally admissible | 01,05 | Synthetic rows |
| COMP-05 | Extra UWH file | Reject | 01 | Delta fixture |
| COMP-06 | Existing UWH member modified | Reject | 01,05 | Delta fixture |
| COMP-07 | Unauthorized mode, rename or path type | Reject | 01,05 | Delta fixtures |
| COMP-08 | Exact 110-member inventory | Structurally admissible | 05 | Membership fixture |
| COMP-09 | Missing implementation or tests | Reject | 05 | Delta fixture |
| COMP-10 | Reordered historical members | Reject | 05 | Digest difference only |
| COMP-11 | Inventory JSON alteration | Reject | 05,06 | Byte comparison |
| COMP-12 | Historical pin against successor | Reject | 01,05 | Pin check |
| COMP-13 | Successor pin against historical source | Reject | 01,05 | Equality check |
| COMP-14 | Self-derived pin, substituted verifier or unknown provenance | Hold or reject as applicable | 02,06 | Independence unestablished |
| COMP-15 | Historical adapter distribution | Preserve identity | 09 | Synthetic comparison |
| COMP-16 | Adapter member or dependency substitution | Reject | 09 | Synthetic change |
| COMP-17 | Installer drift or historical digest mismatch | Reject | 02,09 | Pin only |
| COMP-18 | Mixed revisions, wrong package binding or stale evidence | Reject | 05,06 | Partial binding |
| COMP-19 | UWH-only change | Coverage without prohibited installer activity | 07,08 | Path classification only |
| COMP-20 | Promotion to operational authority | Reject promotion | 10 | Non-authorizing result |

## Findings and salvage decisions

| Audit reference | Disposition |
|---|---|
| L-01 | Incomplete proposal genealogy. Keep original stimuli visible without adding obligations. |
| L-02 | Scope expansion documented. Parallel checkpoint authority unresolved. |
| L-03 | Challenge historical direct classifications 35, 39, 42 and 50. No formal reclassification. |
| L-04 | All 20 COMP labels present. Neither retained workflow directly calls the separate compatibility fixture mode. |
| L-05 | The pinned adapter verifier contains the historical directory comparison and 30-record replay check. Both dependencies are genuine. |
| L-06 | Parallel continuation selected an earlier checkpoint. Preserve original G5 and derivative separately. |
| L-07 | Earlier implementation snapshots unavailable. E3 test identity recorded but original bytes unverified. |
| L-08 | Continuity interruptions predate F2. C2 p.65 and p.114 acknowledged partial work. C3 fixture p.126 lacks isolated case 36. D2/E1 p.138 incorrectly groups 49 and 51. |
| L-09 | Historical totals reconcile arithmetically. No earned progress or qualification percentage follows. |
| L-10 | Accepted main revisions remained unchanged during the audit. No candidate rollback performed. |

F2 was the last likely good interaction on 2026-12-19 at 17:06:18 EST. G1 at 17:13:07 EST ends the suspected diagnostic window. C2 pp.167, 184–186 and 256–267 distinguish stale attachment selection, rendering reports and retrospective inference. No platform cause is established. On recurrence flag the discontinuity, preserve the last verified checkpoint and stop on missing or divergent evidence.

Retain accepted architecture and scoped framework history. Treat the 19 exports, projections, acquisition logic, bindings, tests, inventory and verifier as material for review only. Quarantine workflow changes and successor trust claims from acceptance. Generic inequality may be correct while role validation remains unproven. Change detection does not establish reassessment. Neither test labels nor comparison success establish lifecycle effects.

## Holds and mandatory stops

All earlier holds and limitations carry forward even where abbreviated here. Keep Q04-AH01–14 open and Q04-RL01–16. Keep Q05 AH-01 and AH-09 administrative dispositions, AH-02–08 unresolved, RL01–10 and conditional AC01, AC02, AC10. Preserve Q03 and earlier framework residuals, independent recorder exclusion and real-worker limits. Issues [8](https://github.com/chrisjones77/honeygrit/issues/8) and [9](https://github.com/chrisjones77/honeygrit/issues/9) remain open.

| Register | Retained disposition |
|---|---|
| B-H01 | Scoped design accepted only. |
| B5-H01–03 | Open. Optional index extensions, intermediate path substitution, cumulative budgets. |
| G1-H01–03 | Historical directory and package pin corrections authored only. Remaining native identity domains open. |
| Compatibility review G3-H01–04 | Trust, history, successor pin order and execution boundaries remain unqualified. Executable gate G3 withheld. |
| G5-H01–03 | Maintenance rigidity (high), external review provenance (high), negative coverage (medium). Open. |
| Parallel G6-H04–05 | Checkout contamination (medium) and workflow trust (high). Open. G7 closed none. |
| REC-H01 | Invalid role substitution, cases 04, 05, 21. |
| REC-H02 | Invalidation and reassessment, 07, 08, 23, 24, 46. |
| REC-H03 | Missing evidence versus malformed input, 10, 47. |
| REC-H04 | Acquisition preservation and concurrent changes, 22, 34, 41. |
| REC-H05 | Lifecycle state, 27. |
| REC-H06 | Workflow association independent of parent order, 19, 51. |
| REC-H07 | Assertion discrimination across 01–52. All seven REC findings open. |

Original stop conditions (C2 p.53) cover extra files outside authorized scope, incompatible native contracts, unresolved index detection, weakened acquisition and unreviewed package changes. Revision 2 (C2 p.209) additionally requires a hold and explicit disposition for each condition below.

1. Historical package identities cannot be preserved.
2. Historical comparison cannot be completed.
3. Existing members require unauthorized changes.
4. A seventh file is required.
5. A new digest relies solely on candidate output.
6. Verifier integrity or policy provenance is unestablished.
7. Independent package-to-commit binding is unavailable.
8. Workflow coverage introduces unauthorized execution.
9. Any requirement or obligation would be weakened.
10. Compatibility would implicitly discharge a hold.

## Private evidence index

The owner retains the files privately. No private links, transcripts, candidate code or archives are committed here. SHA-256 values identify observed bytes only. Preserve historical UWH 108 members, proposed 110, adapter 12, installer 11. Original order retained with two insertions. No new package pin accepted.

Originals archive: `HG-Q0405-I01-originals.zip 79369 dea4a1d090d6ad8f394da6b175746f270dcc1882a8bfb6efbf6281f1805da703` (filename, bytes, SHA-256). Original and derived member hashes follow. The five recovered test streams are exact prefixes of F2 matching C2 pp.126, 133, 138, 146 and 158. They do not establish earlier implementation identity.

```text
8e02aabd14ff41864d13a406a5bacfe203a3b431b13408159f8d316be5c56c56  F2/unified-work-harness/subject-identity.mjs
f7b5497fad13209f0155133aa34a3a1475e07209f698206bc037d0ed85b90464  F2/unified-work-harness/subject-identity.test.mjs
267cce158c4240000de93fe7f39421a0842f4a7e5854474acde38b18098889a3  I01-G5/.github/workflows/speckit-4h-golden.yml
7de0fcb9f265c30751d1e6cec137d5e941a9c0e0b9daab0b27229f1f9849e1ac  I01-G5/.github/workflows/speckit-installer.yml
5613d0ad9ca47b8630b422b1df737189d52b625279946e5ebbdd70477a54e047  I01-G5/speckit-4h/package-test.mjs
99362942e275a2fe286fdb8386dbcf7026bb9cdaacfe6b8fdbde8d733caea8dd  I01-G5/unified-work-harness/package-files.json
8e02aabd14ff41864d13a406a5bacfe203a3b431b13408159f8d316be5c56c56  I01-G5/unified-work-harness/subject-identity.mjs
f7b5497fad13209f0155133aa34a3a1475e07209f698206bc037d0ed85b90464  I01-G5/unified-work-harness/subject-identity.test.mjs
f20c2df6b507eabde488e1faba6eaa77e2b31b0df62ab6c37087889216e9b220  recovered-test-prefixes/C3/subject-identity.test.mjs
a7d64f71ba2792bb8b97484c2467d6f9fe2577073b74756bebe2ae5a69081a3d  recovered-test-prefixes/C4-D1/subject-identity.test.mjs
1677a94bacb483565de380309ab331ffa4cf649492f6fd172a5028ddc279ee93  recovered-test-prefixes/D2-E1/subject-identity.test.mjs
e2636d3aba465b585ad6aca0a48febf701c8c2229a57b2f326e68b7ffd5820f8  recovered-test-prefixes/E2/subject-identity.test.mjs
6da4a44ebe91950c65907e83b1b3328becc0d08dfcf6b8dc3269705422c13b6a  recovered-test-prefixes/E4-F1/subject-identity.test.mjs
```

C3's experimental ZIP differs from G5 only in two verifier regular-file checks per workflow and Python bytecode suppression in the installer workflow. No effectiveness claim. Original six-file manifest is also in the [audit](hg-q0405-i01-standdown.md) and C2 p.215. Verify each digest before relying on any copy.

```text
6262002115aa926d302f56e2ff0ec3fffad519c201c17f922b56316fa3d3d0d3  C1
b95ad6e69e189d776bbc40015e4a32b54a275116809d15c714008a71420f72b4  C2
f7ca8e8788b073d03bcb7ea0fc873fb7349d6f87fe33105a36980310b66e23e4  C3
b7222ff9a41324039ac6a73fbfe201fd1130fcf6226f28cf820180b0a2df9310  Parallel ZIP
408f926101426f5501a10127307f86d53a48fe1fed42b991b5595c52539c5186  Parallel golden workflow
8500eafd200fc7ba5210e7d59ac99da481314ff31c134a73d6e96215d2727577  Parallel installer workflow
```

**End state: stood down.** No source selection for resumption, hold release or authorization transfer. Explicit owner direction is required before any engineering activity.
