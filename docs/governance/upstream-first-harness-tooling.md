# Upstream-first harness tooling policy

Owner direction, 2026-12-19. Reusable tooling improvements discovered in HONEYGRIT and other approved reference projects shall ultimately be contributed to the public chrisjones77/skills repository. This is an ownership and contribution policy, not automatic publication or execution authority.

## Ownership and lifecycle
- Public skills owns generic installers, immutable dependency locks and replay, workflow validators, lifecycle adapters, 4H contract bindings, shared verification and conformance tests.
- Reference projects own project requirements, configuration, synthetic fixtures and project-specific evidence. Temporary downstream prototypes must have a traceable upstream disposition.
- Discover, qualify, generalize, propose upstream via reviewed PR, independently accept, merge only with authority, verify package identity, and adopt downstream through immutable pins.
- Do not silently propagate changes or treat successful tests as acceptance. Preserve original evidence, source revisions, compatibility impact, licensing and attribution.
- Exclude Zeta/Zettalabs dependencies, data, identities, IP and infrastructure; do not publish secrets, private data or project-specific sensitive material. No deployment, spending or new execution authority.
- QVCH supplies purpose; UWH remains top-level coordinator; 4H contract functionality governs bounded assignment and authority; Spec Kit supplies requirements lifecycle. Proposed integration must preserve canonical contract and evidence semantics and existing compatibility identifiers.

Q-02 upstream installer extraction and acceptance are complete (skills PR #65). HONEYGRIT PR #12 completed qualification, independent owner acceptance and authorized merge; all three post-merge regressions passed. Administrative closure HG-Q02-CLOSE-001 completed: issue #6 closed completed and PR #10 closed unmerged, branch preserved. PR #10 discovery evidence is preserved and its implementation purpose superseded. See [adoption record](spec-kit-adoption.md) and [Q-03 assessment](q03-interface-assessment.md).

## Q-05 architecture disposition

The accepted [Q-05 assessment](q05-shared-verifier-assessment.md) prefers thin, non-authorizing verification composition over a replacement coordinator, database, contract schema or capability registry. Public skills owns reusable subject adapters, policy primitives and native verification composition; HONEYGRIT owns project policy, fixtures and qualification evidence. Distinguish staged index, working tree, commit and merge subjects; retain independently reviewed verifier identity, native evidence semantics and separate acceptance and release authority. The six work packages are planning boundaries, not implementation authorization or necessarily separate distributions. Independent recorder adoption remains held (AH-02); synthetic assurance must not be promoted to operational assurance. All accepted pins and prior limitations remain unchanged. Issue #9 remains open.

## Q-04 architecture disposition

The accepted [Q-04 assessment](q04-host-enforcement-assessment.md) preserves UWH coordination and native lane-specific accounting while requiring independently provisioned containment before untrusted execution. Generic enforcement and observation primitives belong upstream; HONEYGRIT owns project restrictions, synthetic fixtures and reference evidence. Reuse the installer isolation pattern only within its qualified scope; generalization requires fresh qualification. Q-04 and Q-05 share identity, applicability and conformance foundations without replacing native schemas or creating competing coordinators. Work packages are planning boundaries, not mandatory distributions. Pure Q-05 verification may proceed under separate authority; full lifecycle qualification depends on applicable Q-04 evidence. G1 only; all substantive holds remain open.
