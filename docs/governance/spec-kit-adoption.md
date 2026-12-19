# HG-Q02-ADOPT-001 — downstream qualification record

Status: accepted and merged; administrative closure pending. PR #12, issue #6. Deployment and further downstream propagation not authorized.

## Immutable upstream baseline
- skills PR #65, SK-INSTALL-Q02-ACCEPT-001, accepted head f4292a5bb3d0d0b7ee76e45d5aebe46162141eb3; merged revision b55af441c54b484b26813c8b49341dd373e1d16f.
- Eleven-member installer SHA-256 f1642bffd8e3a67adf1a1b75dfbc38392a06618d7da330f9e3afea2c69911c70.
- Spec Kit v1.3.0 source 34a0d388eac671d656eb05b125ad3ed6056168ed; lock b569d9a5a34a80aef405b8b15d53459576763acd58ed19594ceb79b42697ab99; wheel 8a8be831777e3e02f16cfb5b676033d23b19f19a65eb4d2d61a592379405470b.
- Ubuntu 24.04 x86_64, CPython 3.12.12. Existing QVCH and UWH pins unchanged; adapter adoption not in scope.
- Upstream acceptance: https://github.com/chrisjones77/skills/pull/65#issuecomment-7872787242. All RL-01 through RL-12 carry forward.

## Provenance
PR #10 head a32d01f0218c3f45d1790e3b91e3a398c6ef7280595e5dca4839bf1bd456a8aa, discovery run 50493203719, established reference lock and wheel identities. Upstream extraction supersedes its implementation purpose. Preserve branch and evidence; recommend closure without merge only after PR #12 acceptance and separate authorization. Issue #6 remains open.

## Candidate evidence
Initial framework candidate e671e0d970471d97386d18124542af78aad38d4a2d7cae8382f06613ab31a273: framework run 50526176378 and four regression workflows passed. Native candidate acf40f90dd02cbdd035e2360383cc5017898f0ed3b0f9b06a91263062065b5ac: six workflows passed (50527052037 native, 50527051984 framework, 50527052019 extension, 50527051953 bootstrap, 50527052015 SHA256, 50527051947 v6). Native closure https://github.com/chrisjones77/honeygrit/pull/12#issuecomment-7872952997. Eight mandatory bindings, three local verifier negatives, exact manifest equality, ordinary-user namespace with loopback only, empty routes and zero capabilities, regular-file preservation in extensions/scripts. Runtime session_start dispatch and host enforcement excluded.

## Ownership and limitations
scripts/qualify-spec-kit.sh invokes the exact upstream package; scripts/qualify-native-extension.sh is a fixed project-specific registration boundary, not a general execution interface. No upstream package changes. Mutable hosted dependencies, non-hermetic environment, representative tests, no comprehensive hostile-host or filesystem isolation, no external independent rerun. Source distribution licensing only; no third-party redistribution. No Zeta/Zettalabs dependencies, real OT, live providers, provisioning or deployment.

Final candidate regression and technical review pending. Owner acceptance and merge must be explicit; successful CI is not acceptance.

## Adversarial review corrective increment
Baseline c02bf25e5dfbcc37b7bdc68e4fdfcf406a08b22132c95628fddbaadf027ab46c passed six workflows (50527266717, 50527266654, 50527266646, 50527266674, 50527266787, 50527266668). Review identified limited worktree preservation, unexpected registry hook membership not rejected, UWH digest not enforced in framework smoke test, and inherited registration environment. Corrective code candidate 8ca93dc861ea1359f243f4dc6781dfdda5877dc587a5bd80510fd14a5f8ac9b3 expands worktree snapshot excluding .git, minimizes registration environment, adds fourth registry negative and enforces accepted UWH digest. Corrective qualification pending at time of this record; final evidence and owner disposition to be recorded on PR #12 to avoid self-referential candidate changes.

Downstream residuals: HG-RL01 exact accepted Git revision trust (not independently provisioned verifier); HG-RL02 non-atomic worktree snapshot, not comprehensive metadata or Git internals; HG-RL03 local verifier negatives, not native CLI enforcement; HG-RL04 network namespace not comprehensive hostile-process isolation; HG-RL05 separate structural PyYAML 6.0.2 install version-pinned but unhashed, outside Q-02; HG-RL06 runtime dispatch and host enforcement excluded; HG-RL07 no independent external rerun. Upstream RL-01 through RL-12 remain applicable.

## HG-Q02-CLOSE-001 — post-merge evidence
Owner acceptance https://github.com/chrisjones77/honeygrit/pull/12#issuecomment-7873034303; technical recommendation https://github.com/chrisjones77/honeygrit/pull/12#issuecomment-7873027065. Accepted head 4a3ab82da21f4d9547259d57f2d02d1f518dd2d18468c269baf1835a54bd0057; merged 06eb4ae7e610db1f0123ae5782516d54d45e05ab8a12bb17dac98447dcb619c2. Complete recursive trees matched 52/52 entries. Final six PR runs 50527548365, 50527548401, 50527548473, 50527548442, 50527548404, 50527548493 passed. Post-merge runs 50527765418, 50527765401, 50527765356 passed. Native job 155907155424 reproduced two lock/wheel identities, eight bindings, four registry negatives, namespace isolation and expanded worktree preservation. All upstream RL01-12 and downstream HG-RL01-07 acknowledged. Issue #6 and PR #10 closure separately controlled; preserve discovery branch and evidence. Earlier pending statements are historical snapshots superseded by this section. No deployment.
