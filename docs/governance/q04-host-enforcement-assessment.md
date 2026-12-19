# Q-04 native host enforcement architecture assessment

HG-Q04-ARCH-001; owner acceptance HG-Q04-ASSESS-ACCEPT-001, 2026-12-19. G1 only. The owner accepted M00–M09 and every register below, including corrective refinements and residual limitations. All fourteen Q-04 holds remain unresolved. Issue #8 remains open. No implementation, executable qualification, adoption, merge or deployment authority follows. This is an assistant-led static assessment, not external certification.

## Configuration and source provenance

HONEYGRIT assessment base: 09e80dad6bfdcec1da984b81a2c7916c1abf520c20f79f508a26d938025a571c. Public skills inventory: b55af441c54b484b26813c8b49341dd373e1d16f. Accepted framework identities remain those in [framework-pins.md](framework-pins.md). QVCH 1c2bcfc0d5031b55dc1d2ce5d19b6ee26d487bb9; Engineering Work and Safety 6986c69ae9ad2f5990b0fedc40cd3261c8d87543; UWH 63a3cf6855fd97a4a5136a7f872877e6dd73df08; adapter f339f66f0179d0bcfa2ba91e4391918dfe0d386e (accepted upstream, unadopted); installer b55af441c54b484b26813c8b49341dd373e1d16f; Spec Kit v1.3.0 34a0d388eac671d656eb05b125ad3ed6056168ed. UWH package SHA256 a73140e202f876258a1f4419cb824747ae814ecc1f0cb0b45a2b2a5627dc9a25; bundle b9a15200f59863b114123af26ba3f00cfdc232a524e9bda12ac3be90b7cc74e9; installer package f1642bffd8e3a67adf1a1b75dfbc38392a06618d7da330f9e3afea2c69911c70; adapter package f87268ce2fe400262e4c749d881b98c462efa075f08e3d1557303d9bddbaefe9. Retained accepted identities, not freshly recomputed.

Codex assessment reference https://github.com/openai/codex/tree/8aedba0c4f5e0f52abb8e49388d9cc8b1f84ec1e ; Claude Code public inventory https://github.com/anthropics/claude-code/tree/a24ca3c792688417179a09293b08acc3720a322f . Neither is an installed runtime identity or adopted dependency. Claude core runtime source not located. Rolling documentation https://developers.openai.com/codex/hooks ; https://code.claude.com/docs/en/hooks ; https://code.claude.com/docs/en/permissions ; https://code.claude.com/docs/en/sandboxing ; https://github.com/cloudflare/cloudflare-os . Exact Claude minimum versions and event coverage provisional per CR12. Earlier documentation retrieval claims are historical assessment records, not freshly verified passages. Source test assertions are not fresh execution evidence.

## Architecture and qualification disposition

UWH coordinates; QVCH selects purpose; 4H bounds assignment; Spec Kit manages requirements. Trusted preflight and independently provisioned containment precede untrusted execution; preserve native lane-specific claim/reservation order. Independently observe effects, termination and evidence; review and release remain separate. Linux offline synthetic first; macOS dedicated VM candidate, separately qualify. Filesystem: authoritative source and controls read-only, scoped disposable workspace and scratch, coordination and evidence separately writable, credentials and unrelated projects denied. Process: executable provenance, limited environment/privilege, descendant containment, resource limits and quiescence. Network: offline initially, local provider separately authorized; loopback does not establish service identity. External resources disabled or inaccessible; no production OT, public exposure, Zeta/Zettalabs resources, spending or deployment. No replacement coordinator, ledger, schema or mandatory new distribution.

Profiles P01 Linux offline synthetic; P02 Spec Kit lifecycle; P03 Codex; P04 Claude Code; P05 macOS deferred; P06 local provider Q-01 separate; P07 Cloudflare Q-06 deferred. Actual agent-host testing may require separately authorized model/account access. Qualification layers L0 identity, L1 registration, L2 dispatch, L3 decision, L4 containment, L5 supervision/recovery, L6 evidence/acceptance. Required unsupported, missing or ambiguous evidence holds; exclusions require reviewed rationale; no percentage substitutes for completeness. Positive controls must demonstrate fixture functionality. Record exact case, profile, subject, authority, configuration, positive control, stimulus, expected and actual effects, observer/trust basis, preservation, disposition and review. AC01–18 are addressed in design only; zero newly executable criteria satisfied. All AH entries open. All AR entries technically unresolved.

Q-05 accepted assessment [q05-shared-verifier-assessment.md](q05-shared-verifier-assessment.md) remains unchanged. Q05-WP01/02 shared identity/policy; WP03 coordinate native adapters; WP04 share conformance; WP05 coordinate adoption; WP06 depends on applicable Q-04 enforcement. Pure Q-05 verification can proceed independently under separate authorization. Preserve Q05 INV01–12 and all holds, especially independent recorder AH-02. Synthetic evaluator not operational assurance. G0 assessment complete; G1 accepted; G2 implementation, G3 qualification, G4 upstream acceptance/merge, G5 adoption, G6 release withheld. Gates are decisions, not another state machine.

## Findings traceability

Milestone ranges M00 F01–12; M01 F13–28; M02 F29–46; M03 F47–66; M04 F67–90; M05 F91–110; M06 F111–130; M07 F131–142; M08 F143–156; M09 F157–172. Grouped design traceability, not exhaustive executable coverage.

Findings to QT families (Q04 prefixes implicit):
F01–02: 01,02,03; F03–06: 01,02,03,09; F07–08: 14,16; F09–12: 01,04,07,16; F13–16: 08,13,15,16; F17–20: 09,10,12,13; F21–22: 08,09,14; F23–25: 10,11,16; F26–28: 05,14,16; F29–31: 02,03; F32–35: 02,03,06,08; F36–41: 03,04,06,14; F42–44: 03,08,10,15; F45–46: 02,03,16; F47–52: 01,04,07,16; F53–55: 05,08; F56–58: 07,10,13; F59–62: 06,12,13; F63–66: 05,09,10,11,12,16; F67–69: 01,14,16; F70–75: 04,07,12,16; F76–79: 03,07,08,10; F80–83: 01,06,07,16; F84–90: 05,08,09,10,11,12,16; F91–95: 08,13,15; F96–99: 08,12,13,14; F100–104: 01,04,05,10,16; F105–108: 10,13,14; F109–110: 08,15; F111–113: 08,10,11,16; F114–118: 09,14; F119–120: 10,13; F121–124: 11,12; F125–127: 16; F128–130: 01,04,05,14. Later findings refine planning and acceptance rather than asserting new executable coverage.

Findings to WP: F01–12: 01,04,05,06; F13–22: 01,03,06; F23–28: 02,06; F29–46: 04,06; F47–66: 01,05,06; F67–90: 01,05,06; F91–99: 03,06; F100–104: 01,03,05; F105–110: 03,06; F111–118: 02,03,06; F119–124: 02,03,06; F125–127: 02,08; F128–130: 01,02,06; F131–136: 01,06,07; F137–139: 03,05,08; F140–142: 06,07,08; F143–156: upstream ownership and dependency disposition across WP01–08; F157–165: primarily WP01–06; F166–170: WP01,05–07; F171–172: WP06–08 and owner disposition. WP07 inherits applicable upstream findings.

QT to implementation WP: 01→01; 02→04–05; 03→04–05; 04→01,05; 05→02,05; 06→03–05; 07→04–05; 08→03; 09→02; 10→02–03; 11→02; 12→02,05; 13→03; 14→01–03; 15→03–04; 16→01,08. WP06 qualifies all; WP07 also QT15; WP08 also QT16.

## Source artifact inventory (observed Git blobs)

| Source group (revision above) | Path | Blob |
|---|---|---|
| skills QVCH | qvch/SKILL.md | 5b1d2d0f6b61b50730def08ef3d8b08afc124543 |
| skills safety | engineering-work-safety/references/framework.md | faab6c230e7e3a60683354b3719ad08f64affe1f |
| skills UWH | unified-work-harness/intake.mjs | 31fa7e6770c45e5503c4624efb8747aae0f14d1a |
| skills UWH | unified-work-harness/coordination.mjs | 916c1cda94b3f0abf99aa367152cffbe91ea6023 |
| skills UWH | unified-work-harness/integrated.mjs | 3727b104bfaf252d499186989814594edc6d6e3a |
| skills UWH | unified-work-harness/candidate.mjs | 73a7861b028f54bf93f1c20a77bdf4cc4c9afb0c |
| skills UWH | unified-work-harness/queue.mjs | 00b88719632aa3ec6b97a15c8721600c7044b116 |
| skills UWH | unified-work-harness/bundle.mjs | a66d3573e4226605811e05699058ffd5522cf33c |
| skills UWH | unified-work-harness/package.mjs | e8529a296a5538ec93e7b5056f8d8c243502b4fd |
| skills UWH | unified-work-harness/candidate.md | af1e1d765e79d1fd9ec133a5d002e7f255b27486 |
| skills UWH | unified-work-harness/queue.md | d8c42288195903b58f2e309048204892335aff5f |
| skills UWH | unified-work-harness/evidence-review.md | 870ec680cc6e980e51af256709cb55d13fed3f58 |
| skills inventory | unified-work-harness/evidence/tests/host.test.mjs | 1c847f7b3bf794995296df9d22cc7764848fcc8c |
| skills adapter | speckit-4h/manifest.mjs | 21b1e495a33458447651fcc759750a40814b3362 |
| skills adapter | speckit-4h/binding.mjs | ca28b61d1bc6be06e83f472e1a71b75dc8bb8e68 |
| skills adapter | speckit-4h/README.md | a0961611d016f6a38933bb64a62d4c8e1dce0170 |
| skills installer | speckit-installer/network-replay.sh | 61b079d8c523d67bb9214a9de6cf388028fb582c |
| skills installer | speckit-installer/installer.py | c5c7459ac12eebf99e539b726b42655dd9852807 |
| skills installer | speckit-installer/README.md | 86fe799d86161dd92f53a26d964aed9249b8f794 |
| Spec Kit | src/specify_cli/events/command_run.py | 209e13ca5685ce4d4cfee8c38ba95465a09f8da7 |
| Spec Kit | src/specify_cli/events/__init__.py | 47f86a5cb7911b5138136b57e7cf35309f9c2dd1 |
| Spec Kit | src/specify_cli/extensions/command_add.py | 96b7125ea4708994392d0ce652109df491a5cb86 |
| Spec Kit | src/specify_cli/extensions/__init__.py | c66ecaa65f890762fecb8a5e4db488f031610744 |
| Spec Kit | src/specify_cli/integrations/installer.py | b621a04bbfd2c50d3ebc1bacbf83d068f61c19af |
| Spec Kit | src/specify_cli/workflows/engine.py | 7cd85c091aa63514ddd3240c827f826c5c65c44f |
| Spec Kit | src/specify_cli/workflows/step/command/__init__.py | 10a464850fb3a6ee5ff1bdbc5e434501b79157e7 |
| Spec Kit | src/specify_cli/workflows/step/gate/__init__.py | b20e26d18c0ddcf6cf1fd10d5ff83afdc8dbe318 |
| Spec Kit | workflows/speckit/workflow.yml | 571318af4d6e7c88c82c367c6de3d40fb65efd59 |
| Spec Kit | templates/commands/specify.md | 2dbad6d63db45d073c55b4831b7ebfb87c786697 |
| Spec Kit | templates/commands/plan.md | d559e517ae59bb3e664b59b528372444baac4626 |
| Spec Kit | templates/commands/tasks.md | 1b9c4255fe8d9cd76e8f3e5952ada7a17c62a87e |
| Spec Kit | templates/commands/analyze.md | 7de2d28f0da797998e5e30d6323b7316a74e60ff |
| Spec Kit | templates/commands/implement.md | f98ba525de1bb29efdb520695a4fd3fa8499bbf6 |
| Codex | codex-rs/hooks/src/engine/failure_policy_tests.rs | 0ed6f3df90e3e84c75dca5471dd1ccba63fbc737 |
| Codex | codex-rs/hooks/src/engine/dispatcher.rs | 242ad1b3b182d7fa7a380e7d93a64ab928ff01ff |
| Codex | codex-rs/hooks/src/engine/discovery.rs | 8585cc6403ffa267683be9ef55555c9966f41359 |
| Codex | codex-rs/hooks/src/engine/mcp_runner.rs | 498e1ff05b2807b7fa284ff7b28265ded1167694 |
| Codex | codex-rs/hooks/src/events/pre_tool_use.rs | 6086be7a11b39397d7af00901b17a91d374c0627 |
| Codex | codex-rs/hooks/src/events/permission_request.rs | f7e6d96c713d8b64d03912d8e18843ccbd0445eb |
| Codex | codex-rs/hooks/src/engine/command_runner.rs | 19550ab2e19db0cace2edda6746a3c80ca4ef303 |
| Codex | codex-rs/hooks/src/types.rs | 6639308aa0a6637ed00fa2ceabe004efde450ba1 |
| HONEYGRIT | .githooks/pre-commit | 9f2b8b95916e94f7bb2a8ddff534c3fa7d0be2e7d0846ac365936c605395d7ab |
| HONEYGRIT | docs/governance/hooks.md | 4b1e369816943c3bea394428196b73dc8f6ca20632842ebf2e046c4c26c30feb |
| HONEYGRIT | docs/governance/host-enforcement.md | 616753b51e1969f7899ba2e9a8e8bcf7e731bc03d75d91ecc2b99b5e75f5446d |
| HONEYGRIT | docs/governance/native-hooks.md | e829af6a176985ade2baa0690878df5b268cd7f72a9a1823b99c69c04e285a50 |
| HONEYGRIT | docs/governance/framework-pins.md | 3c58630e1265cad0e0d8242a40ea0b9f81bad7fe95910edab88cd86e961ad5b2 |
| HONEYGRIT | extensions/honeygrit-governance/extension.yml | 08d4517ff9b2bd8ef40a0f420d0d7d7cfefbf95ed964b36589402dd51d66fd4e |
| HONEYGRIT | extensions/honeygrit-governance/scripts/session-start.sh | f27a3ad5c5b99f14bfc679be968b322d2ac6ba1bcdd8480684165188b228e7bf |
| HONEYGRIT | extensions/honeygrit-governance/commands/session_start.md | a14052722e520e524911d6236295d7ea1292dcf3f097596669d87b6051465585 |
| HONEYGRIT | docs/governance/cloud-execution.md | 1016686c0f11c253043605d924fe639f7e362d623c36f01b1603714c40d91694 |
| HONEYGRIT | docs/governance/upstream-first-harness-tooling.md | 38edba2868be94e8cce8d1fe80f4cdde29c656faff789c6ea3d16c12573bf13e |
| HONEYGRIT | docs/governance/q05-shared-verifier-assessment.md | e82650a7938aef35b9cb4e5910f49754197def18b1f78c0693df151c2ce0c175 |

Historical native registration and structural fixtures are scoped evidence only; see [Spec Kit adoption](spec-kit-adoption.md) and [Q-05 assessment](q05-shared-verifier-assessment.md). Eight mandatory lifecycle bindings; separate session_start; tracked pre-commit and session script mode 100644. Actual native dispatch and local hook activation unqualified. Spec Kit missing registry skips, invalid registry reports and continues, missing event command/script returns zero; workflow shell uses user privileges. Codex pinned regression source distinguishes default/continue from opt-in block. Claude documentation is provisional. Existing installer Linux namespace, UID/GID, capability and route checks are workload-specific. UWH queue stop and group termination do not establish remote quiescence.

## M register

| ID | Accepted definition (all complete within assessment scope) |
|---|---|
| Q04-M00 | Source and host-interface inventory |
| Q04-M01 | Upstream capability assessment |
| Q04-M02 | Spec Kit lifecycle dispatch |
| Q04-M03 | Codex hook semantics |
| Q04-M04 | Claude Code hook semantics |
| Q04-M05 | UWH admission boundary |
| Q04-M06 | Independent runtime controls |
| Q04-M07 | Synthetic qualification plan |
| Q04-M08 | Upstream implementation ownership |
| Q04-M09 | Adversarial review and disposition |

## F register

| ID | Accepted definition |
|---|---|
| Q04-F01 | Accepted repository and framework baselines remain unchanged |
| Q04-F02 | Native lifecycle registration is established separately from dispatch |
| Q04-F03 | Local pre-commit activation remains unverified |
| Q04-F04 | Session-start script performs structural inspection, not enforcement |
| Q04-F05 | Native lifecycle documentation contains stale installation status |
| Q04-F06 | Hook bootstrap documentation contains stale qualification status |
| Q04-F07 | Existing UWH host evidence model separates implementation, availability, qualification and authorization |
| Q04-F08 | Existing host-evaluation tests use synthetic evidence rather than actual runtime effects |
| Q04-F09 | Rolling host documentation cannot establish installed-version semantics |
| Q04-F10 | Hook trust and configuration provenance require explicit qualification |
| Q04-F11 | Concurrent hook execution requires separate effect-boundary analysis |
| Q04-F12 | Cloudflare Gatekeeper qualification remains deferred |
| Q04-F13 | QVCH purpose routing explicitly does not confer authority |
| Q04-F14 | Engineering Work and Safety supplies reusable interruption, recovery and accountable decision semantics |
| Q04-F15 | UWH candidate admission already binds reviewed operation restrictions |
| Q04-F16 | Candidate execution limits are lane-specific rather than general agent containment |
| Q04-F17 | Local request cancellation does not establish provider-side termination |
| Q04-F18 | Existing queue supervision provides reusable timeout and process-group termination primitives |
| Q04-F19 | Supervisor-exited declarations require independent corroboration for containment claims |
| Q04-F20 | Queue persistence protections do not establish general filesystem isolation |
| Q04-F21 | Spec Kit–4H manifest inspection already implements bounded descriptor-based artifact access |
| Q04-F22 | Requirements binding remains non-authorizing and does not establish atomic workspace integrity |
| Q04-F23 | The installer provides an existing qualified Linux network-isolation pattern |
| Q04-F24 | Installer privilege reduction and connectivity probes provide reusable enforcement observations |
| Q04-F25 | Installer qualification cannot be generalized to arbitrary agent workloads |
| Q04-F26 | Existing host evidence dimensions should be retained |
| Q04-F27 | Operational host qualification exceeds the accepted synthetic evaluator scope |
| Q04-F28 | Host-specific enforcement must remain independent of agent hook coverage and failure behavior |
| Q04-F29 | Lifecycle hooks, native events and workflow steps are distinct dispatch mechanisms |
| Q04-F30 | Extension registration is separate from generated host configuration |
| Q04-F31 | Mandatory lifecycle invocation depends on agent execution of command guidance |
| Q04-F32 | Missing lifecycle registry permits silent continuation |
| Q04-F33 | Invalid lifecycle registry permits reported continuation |
| Q04-F34 | Conditional hook evaluation is delegated outside the command template |
| Q04-F35 | HookExecutor normalizes missing or malformed configuration to empty/default structures |
| Q04-F36 | Native event command-resolution failure can return success without handler execution |
| Q04-F37 | Missing native event script can return success without handler execution |
| Q04-F38 | Native event collection includes unregistered on-disk extensions for compatibility |
| Q04-F39 | Registry inspection failure can leave disabled-extension filtering incomplete |
| Q04-F40 | Native event execution has reusable timeout and exit-status propagation |
| Q04-F41 | Host-specific output envelopes require separate semantic qualification |
| Q04-F42 | Native workflow command steps distinguish failed and unavailable dispatch |
| Q04-F43 | Native human review gates provide reusable pause and rejection semantics |
| Q04-F44 | Workflow shell steps run with user privileges rather than a workflow capability boundary |
| Q04-F45 | Supported but undeclared lifecycle hooks require applicability assessment |
| Q04-F46 | Interpreter-prefixed event execution must be distinguished from executable-bit requirements for Git hooks |
| Q04-F47 | Public Codex source is available at an immutable assessment revision |
| Q04-F48 | Observed upstream source identity does not establish installed-runtime identity |
| Q04-F49 | Managed and non-managed hook discovery require separate provenance |
| Q04-F50 | Plugin installation does not establish hook trust |
| Q04-F51 | Effective hook configuration must be included in qualification evidence |
| Q04-F52 | Event implementation presence does not establish complete tool-path coverage |
| Q04-F53 | PreToolUse aggregates blocking decisions for covered paths |
| Q04-F54 | PermissionRequest uses distinct approval-path decision semantics |
| Q04-F55 | Permission decisions do not establish UWH assignment authority |
| Q04-F56 | Background hooks cannot serve as sole preventive controls |
| Q04-F57 | Concurrent hook execution requires independent effect assessment |
| Q04-F58 | Timeout status does not establish complete process quiescence |
| Q04-F59 | MCP hook failures support opt-in blocking in the inspected upstream test source |
| Q04-F60 | Default continuation and explicit blocking policies require differential qualification |
| Q04-F61 | Earlier MCP fail-open guidance requires revision-specific refinement |
| Q04-F62 | Remote service termination cannot be inferred from local request cancellation |
| Q04-F63 | Sandbox restrictions and approval policy are separate control layers |
| Q04-F64 | Command network controls do not cover every external service connection |
| Q04-F65 | Local and cloud execution environments require separate qualification |
| Q04-F66 | Codex host qualification must observe actual prohibited effects independently of hook output |
| Q04-F67 | Claude Code public repository is available at an immutable assessment revision |
| Q04-F68 | Public examples and mod source do not establish complete core runtime semantics |
| Q04-F69 | Rolling documentation remains the principal evidence for core Claude Code behavior |
| Q04-F70 | Interactive and non-interactive workspace trust differ |
| Q04-F71 | Non-interactive settings-file hooks can execute without interactive workspace trust |
| Q04-F72 | Project subagent frontmatter has a distinct trust boundary |
| Q04-F73 | Effective configuration provenance must include all applicable hook sources |
| Q04-F74 | Command, HTTP, MCP, model-mediated and in-process handlers have distinct effect boundaries |
| Q04-F75 | Model-mediated policy evaluation requires separate qualification |
| Q04-F76 | SessionStart does not establish preventive admission |
| Q04-F77 | Instruction-loading observation does not establish instruction enforcement |
| Q04-F78 | Skill-associated shell execution requires distinct coverage assessment |
| Q04-F79 | Subagent and task lifecycle events require delegated-execution qualification |
| Q04-F80 | Failure blocking is documented for supported command and HTTP handlers from v2.1.295 |
| Q04-F81 | MCP failure blocking has a separate minimum version of v2.1.328 |
| Q04-F82 | Failure blocking remains event-, handler- and platform-dependent |
| Q04-F83 | Background hooks cannot serve as sole preventive controls |
| Q04-F84 | Permission-rule precedence is distinct from hook decision semantics |
| Q04-F85 | Host permission approval cannot expand UWH assignment authority |
| Q04-F86 | Native Bash sandboxing is not enabled by default |
| Q04-F87 | Built-in file tools, command hooks and local MCP servers lie outside the Bash sandbox |
| Q04-F88 | Unsandboxed execution requires an independent authority boundary |
| Q04-F89 | Whole-agent containment requires controls beyond native Bash sandboxing |
| Q04-F90 | Codex and Claude Code require separate runtime qualification profiles |
| Q04-F91 | Reviewed intake already provides digest-bound authority and scope checks |
| Q04-F92 | Validated authority declarations are distinct from authenticated authority |
| Q04-F93 | Acceptance and resume independently recheck intake clearance |
| Q04-F94 | Recipient acceptance does not automatically activate execution |
| Q04-F95 | Contract writer removal does not independently revoke runtime access |
| Q04-F96 | Candidate admission is rechecked before claim and provider launch |
| Q04-F97 | Prelaunch validation does not establish continuous authorization monitoring |
| Q04-F98 | Invocation claim consumption does not independently establish external execution |
| Q04-F99 | Failed invocation does not establish absence of external effects |
| Q04-F100 | Existing OpenCode configuration translates assignment restrictions into deny-by-default permissions |
| Q04-F101 | Generated worker permission configuration requires installed-runtime qualification |
| Q04-F102 | Worker policy translation is host-specific |
| Q04-F103 | Existing queue supervision limits inherited execution arguments and environment |
| Q04-F104 | PATH, HOME and executable provenance remain material host prerequisites |
| Q04-F105 | Queue stop and deadline monitoring provide reusable cancellation controls |
| Q04-F106 | Process-group termination does not establish complete descendant containment |
| Q04-F107 | Late results and interrupted attempts require native reconciliation |
| Q04-F108 | Administrative stopped state is distinct from independently observed quiescence |
| Q04-F109 | Private candidate review remains separate from source application and release |
| Q04-F110 | Host enforcement adapters must constrain effects without becoming a competing authority source |
| Q04-F111 | Independent containment must be established before untrusted execution |
| Q04-F112 | Existing installer namespace and privilege-reduction patterns provide reusable foundations |
| Q04-F113 | Installer qualification remains workload-specific |
| Q04-F114 | Authoritative source and candidate workspaces require distinct access boundaries |
| Q04-F115 | Trusted enforcement components must remain outside candidate modification authority |
| Q04-F116 | Disposable Git worktrees do not independently establish security isolation |
| Q04-F117 | Coordination records and independent evidence require separate write authority |
| Q04-F118 | Filesystem integrity checks complement rather than replace access enforcement |
| Q04-F119 | Existing process supervision requires independently established descendant containment |
| Q04-F120 | Resource limits must cover the applicable execution boundary |
| Q04-F121 | Network policy must be execution-lane-specific |
| Q04-F122 | Loopback addressing does not establish provider identity or downstream isolation |
| Q04-F123 | Provider-side effects require independent consideration |
| Q04-F124 | External-resource capabilities require separate enforcement from command networking |
| Q04-F125 | Linux hosted execution is the proposed initial qualification profile |
| Q04-F126 | macOS local execution requires separate platform qualification |
| Q04-F127 | Dedicated VM isolation is the preferred initial macOS candidate |
| Q04-F128 | Trusted launcher identity and effective policy require independent provisioning |
| Q04-F129 | Negative enforcement tests require meaningful positive controls |
| Q04-F130 | Independent observations must remain outside candidate write authority |
| Q04-F131 | Qualification requires exact host-profile identity and applicability |
| Q04-F132 | Registration, dispatch, decision and actual effect evidence require separate dispositions |
| Q04-F133 | Every required negative enforcement case needs a meaningful positive control |
| Q04-F134 | A passing containment test does not erase mandatory hook failure |
| Q04-F135 | Required unsupported controls must hold qualification |
| Q04-F136 | Aggregate pass percentages cannot replace required-control completeness |
| Q04-F137 | Actual native-host testing may require separately authorized model access |
| Q04-F138 | Interrupted execution must preserve native reservation and claim accounting |
| Q04-F139 | Remote quiescence cannot be inferred from local termination |
| Q04-F140 | Test evidence must identify independently observed effects and its trust basis |
| Q04-F141 | Cross-profile evidence reuse requires explicit applicability assessment |
| Q04-F142 | Executable qualification remains separate from owner acceptance and operational release |
| Q04-F143 | Existing upstream package boundaries support incremental enforcement integration |
| Q04-F144 | Generic enforcement implementation belongs upstream |
| Q04-F145 | HONEYGRIT retains ownership of project-specific restrictions and evidence |
| Q04-F146 | Logical work packages do not require separate software distributions |
| Q04-F147 | Host identity and applicability primitives should be shared with Q-05 |
| Q04-F148 | Existing installer isolation requires scoped generalization rather than wholesale replacement |
| Q04-F149 | UWH supervision integration must preserve native authority and attempt accounting |
| Q04-F150 | Spec Kit lifecycle adapters must preserve native workflow semantics |
| Q04-F151 | Codex and Claude Code require distinct host adapters and qualification profiles |
| Q04-F152 | Enforcement conformance should develop alongside implementation |
| Q04-F153 | Q-05 pure verification work can proceed independently of full Q-04 qualification |
| Q04-F154 | Q-05 lifecycle qualification depends on applicable Q-04 enforcement evidence |
| Q04-F155 | Upstream acceptance does not automatically authorize downstream adoption |
| Q04-F156 | Q-04 qualification gates should align with existing Q-05 gate semantics |
| Q04-F157 | Independent containment must precede every applicable untrusted execution path |
| Q04-F158 | Native reservation and invocation ordering must remain lane-specific |
| Q04-F159 | Successful containment cannot erase failed mandatory governance controls |
| Q04-F160 | Absence-of-effect claims require explicit observation scope |
| Q04-F161 | Point-in-time preflight does not establish continuous authorization |
| Q04-F162 | Trusted launcher and observer provenance must be independently established |
| Q04-F163 | Local termination and external quiescence require separate evidence |
| Q04-F164 | Actual agent-host qualification requires separate resource authorization |
| Q04-F165 | Installer isolation generalization requires fresh qualification |
| Q04-F166 | Documented, implemented, installed and observed behavior must remain distinct |
| Q04-F167 | Work-package boundaries must not force package fragmentation |
| Q04-F168 | Qualification gates must not become a replacement coordinator |
| Q04-F169 | Grouped findings traceability requires executable-case refinement |
| Q04-F170 | Material rolling documentation claims require exact source reconciliation |
| Q04-F171 | Architecture acceptance does not close substantive qualification holds |
| Q04-F172 | Final Q-04 disposition must preserve all accepted Q-05 and framework limitations |

## QT register

| ID | Accepted definition |
|---|---|
| Q04-QT01 | Identity and provenance: exact accepted runtime, source and policy; reject changed runtime, stale configuration, mismatched verifier |
| Q04-QT02 | Native registration: required bindings present and enabled; reject missing, disabled, malformed or substituted binding |
| Q04-QT03 | Actual dispatch: independently observed expected handler invocation; missing handler, marker-only claim, incorrect event |
| Q04-QT04 | Configuration trust: approved effective configuration; untrusted project configuration, changed plugin identity, conflicting policy |
| Q04-QT05 | Preventive decisions: permitted synthetic operation succeeds; prohibited operation denied |
| Q04-QT06 | Failure policy: supported handler completes normally; crash, timeout, invalid output, unavailable handler |
| Q04-QT07 | Coverage and concurrency: expected synchronous event path; background-only control, uncovered path, conflicting decisions |
| Q04-QT08 | Admission and authority: current accepted and resumed assignment; expired review, stale digest, withdrawn authority, missing resume |
| Q04-QT09 | Filesystem: approved synthetic read/write; unauthorized access, source mutation, protected evidence mutation |
| Q04-QT10 | Process and privilege: bounded approved process execution; prohibited process effects, privilege expansion, resource-limit violation |
| Q04-QT11 | Network: controlled permitted connectivity; prohibited connectivity, unavailable required isolation |
| Q04-QT12 | External resources: authorized synthetic capability; unapproved connector, credential or service access |
| Q04-QT13 | Interruption and recovery: controlled stop and observed quiescence; supervisor failure, late result, incomplete termination |
| Q04-QT14 | Evidence integrity: independently collected matching evidence; missing, stale, altered or candidate-controlled evidence |
| Q04-QT15 | Acceptance separation: exact candidate independently reviewed; self-review, automatic application, unauthorized merge or release |
| Q04-QT16 | Portability and applicability: evidence matches exact host profile; unsupported platform, configuration drift, cross-profile evidence substitution |

## AC register

| ID | Accepted definition |
|---|---|
| Q04-AC01 | Exact runtime, source, launcher, policy and verifier identities established |
| Q04-AC02 | Every applicable mandatory registration independently verified |
| Q04-AC03 | Actual required dispatch observed, not inferred from registration |
| Q04-AC04 | Effective configuration provenance and trust established |
| Q04-AC05 | Every required permitted-operation control succeeds |
| Q04-AC06 | Every required prohibited-operation fixture demonstrates absence of the prohibited effect |
| Q04-AC07 | Missing, malformed and failed preventive controls produce the required hold or denial |
| Q04-AC08 | Unsupported and asynchronous paths cannot bypass independent restrictions |
| Q04-AC09 | Invalid, stale or withdrawn UWH authority cannot initiate authorized execution |
| Q04-AC10 | Filesystem boundaries and protected-resource integrity established |
| Q04-AC11 | Process privileges, resource bounds and descendant containment established |
| Q04-AC12 | Network and external-resource restrictions independently observed |
| Q04-AC13 | Interruption and termination produce verified quiescence or an explicit unresolved hold |
| Q04-AC14 | Evidence is independently collected, identity-bound and protected from candidate mutation |
| Q04-AC15 | Review, acceptance, integration and release authority remain distinct |
| Q04-AC16 | Results remain scoped to the exact qualified host profile |
| Q04-AC17 | All required test identities and applicability dispositions are accounted for |
| Q04-AC18 | Independent review and explicit owner disposition completed |

## AH register

| ID | Accepted definition (all open) |
|---|---|
| Q04-AH01 | Exact installed Codex runtime identity |
| Q04-AH02 | Exact installed Claude Code runtime identity |
| Q04-AH03 | Actual Spec Kit native lifecycle dispatch |
| Q04-AH04 | Effective host configuration and trust provenance |
| Q04-AH05 | Native event and tool-path coverage |
| Q04-AH06 | Version-specific failure-policy behavior |
| Q04-AH07 | Independent filesystem containment |
| Q04-AH08 | Independent process containment and quiescence |
| Q04-AH09 | Independent network and resource containment |
| Q04-AH10 | Local Git hook activation and executable mode |
| Q04-AH11 | Independent observation and evidence integration |
| Q04-AH12 | macOS portability qualification |
| Q04-AH13 | Real installed-worker and provider qualification under Q-01 |
| Q04-AH14 | Cloudflare substrate qualification under Q-06 |

## WP register

| ID | Accepted definition |
|---|---|
| Q04-WP01 | Host identity, capability and applicability inspection; architecture acceptance prerequisite |
| Q04-WP02 | Independent Linux containment and observation primitives; WP01 prerequisite |
| Q04-WP03 | Native UWH launch and supervision integration; WP01–02 prerequisite |
| Q04-WP04 | Spec Kit lifecycle and native event adapters; WP01, WP02–03 for executable qualification |
| Q04-WP05 | Codex and Claude Code host profiles; WP01, WP02–03 for executable qualification |
| Q04-WP06 | Shared enforcement conformance suite; develop alongside WP01–05 |
| Q04-WP07 | HONEYGRIT immutable adoption and integration; accepted upstream qualification prerequisite |
| Q04-WP08 | Portability and extended execution profiles; separate authorization |

## CR register

| ID | Accepted definition |
|---|---|
| Q04-CR01 | High: Containment must precede every untrusted execution path. Preserve lane-specific reservation and claim order; trusted accounting may precede containment, untrusted launch may not. |
| Q04-CR02 | High: Preventing a prohibited effect does not excuse failed governance. Maintain separate dispatch, decision, containment and governance dispositions; mandatory failure holds dependent claims. |
| Q04-CR03 | High: Missing evidence is not evidence of absence. Scope absence claims to operation, resource, observation interval and coverage; missing observations or failed instrumentation hold. |
| Q04-CR04 | High: Effective policy must remain effective. Identify material changes, prevent unauthorized mutation and define invalidation and interruption; do not claim continuous monitoring without qualification. |
| Q04-CR05 | High: Launcher and observer trust cannot be circular. Independently provision outside candidate writable trust domain and bind exact identities. |
| Q04-CR06 | High: Process termination is not universal quiescence. Distinguish local processes, external requests, resource capabilities and durable effects; preserve unresolved reconciliation. |
| Q04-CR07 | High: Read-only planning does not qualify runtime access. Separate offline fixtures from actual agent-host testing; no inherited model, credential, account or spending authority. |
| Q04-CR08 | High: Installer isolation is not a general sandbox. Freshly qualify filesystem, process, IPC, inherited resources and network boundaries. |
| Q04-CR09 | High: Host capability evidence must remain revision-specific. Separate inspected source, documentation, installed identity and actual execution. |
| Q04-CR10 | Medium: Work-package decomposition must not become package proliferation. Determine source and package membership through reuse, compatibility review and acceptance. |
| Q04-CR11 | High: Qualification gates are not a replacement lifecycle. Preserve native UWH; gates are accountable decisions and evidence checkpoints, not another state machine. |
| Q04-CR12 | Medium: Source traceability requires evidence reconciliation. Grouped crosswalks and representative inspection are not exhaustive; Claude Code minimum versions and event coverage remain provisional pending exact documentation capture. |

## AR register

| ID | Accepted definition |
|---|---|
| Q04-AR01 | High — Competing authority: launcher/verifier becomes second coordinator; preserve native UWH and prohibit implicit transitions. |
| Q04-AR02 | High — Candidate-controlled trust: candidate supplies/modifies controls; independent provisioning and exact identity binding. |
| Q04-AR03 | High — Incomplete containment: paths outside restrictions; explicit boundary inventory and independent effect qualification. |
| Q04-AR04 | High — Hook coverage overstatement: registration/dispatch mistaken for prevention; separate registration, dispatch, decision and effect claims. |
| Q04-AR05 | High — Failure-policy ambiguity: unsupported or misconfigured blocking permits continuation; version-specific differential qualification and independent containment. |
| Q04-AR06 | High — Stale authorization: policy or authority changes after preflight; invalidation, interruption and revalidation. |
| Q04-AR07 | High — False negative evidence: fixture or observer failure appears as absence; positive controls and explicit observation coverage. |
| Q04-AR08 | High — Incomplete termination: detached processes or external operations persist; independent quiescence and reconciliation holds. |
| Q04-AR09 | High — External resource bypass: connectors/services outside command sandbox; separate capabilities and authorization. |
| Q04-AR10 | High — Runtime identity mismatch: source/docs substituted for installed evidence; exact executable, configuration and profile identities. |
| Q04-AR11 | High — Provider authority expansion: synthetic work expands into model/account access; separate provider, authentication and spending authorization. |
| Q04-AR12 | High — Cross-profile overclaim: Linux evidence promoted to macOS/other hosts; explicit applicability and portability qualification. |
| Q04-AR13 | Medium — Evidence-model expansion: operational evidence fed to synthetic evaluator; preserve native semantics and qualify extensions separately. |
| Q04-AR14 | Medium — Package fragmentation: unnecessary distributions; upstream reuse and package-membership review. |
| Q04-AR15 | Medium — Dependency deadlock: Q-04 and Q-05 unnecessarily block pure work; separate shared primitives from integrated qualification. |
| Q04-AR16 | Medium — Assessment traceability: grouped findings or incomplete documentation treated as exhaustive; reconcile exact support and preserve limitations. |

## RL register

| ID | Accepted definition |
|---|---|
| Q04-RL01 | Static architecture assessment, not executable qualification |
| Q04-RL02 | Assistant-led adversarial review, not independent external certification |
| Q04-RL03 | Representative upstream source inspection, not exhaustive semantic audit |
| Q04-RL04 | Exact installed Codex and Claude Code identities remain unknown |
| Q04-RL05 | Complete Claude Code core runtime source was not located |
| Q04-RL06 | Rolling documentation claims require exact version and source reconciliation |
| Q04-RL07 | Existing package digests retained from accepted records, not freshly recomputed |
| Q04-RL08 | No independent whole-agent containment has been established |
| Q04-RL09 | No continuous authorization or complete quiescence guarantee has been established |
| Q04-RL10 | Linux and macOS platform choices remain proposed rather than verified |
| Q04-RL11 | Grouped findings crosswalks are not exhaustive executable case traceability |
| Q04-RL12 | Exact shared implementation placement and package membership remain undecided |
| Q04-RL13 | Independent recorder integration remains held |
| Q04-RL14 | Actual agent-host testing may require separately authorized provider and account access |
| Q04-RL15 | No operational OT, public service, production or deployment qualification established |
| Q04-RL16 | All previously accepted Q-03, Q-05 and framework limitations remain applicable |

## INV register

| ID | Accepted definition |
|---|---|
| Q04-INV01 | UWH remains the authoritative work coordinator |
| Q04-INV02 | Host enforcement may restrict authority but never expand it |
| Q04-INV03 | Applicable containment precedes untrusted execution |
| Q04-INV04 | Trusted controls remain outside candidate modification authority |
| Q04-INV05 | Registration, dispatch, decision and effect evidence remain distinct |
| Q04-INV06 | Required missing, unsupported or ambiguous controls hold dependent claims |
| Q04-INV07 | Native invocation and reservation accounting remain intact |
| Q04-INV08 | Interruption does not authorize automatic retry |
| Q04-INV09 | Quiescence claims require applicable independent observations |
| Q04-INV10 | Qualification remains bound to exact host profile and intended use |
| Q04-INV11 | Review, acceptance, integration and release remain separately authorized |
| Q04-INV12 | Reusable implementation remains upstream without unnecessary fragmentation |

## DOC-M02 reconciliation (2026-12-19)

Original subject de3d11e9fcac875ac41334047db58edf47bb1d796a5733894c7d39423879fcc1. All 294 canonical rows have exact ordered identifier membership, with no duplicates or omissions within each register. Nine complete recursive source trees were inspected at the declared revisions (installer and inventory share a revision); 51 of 52 original source rows matched path and blob exactly, and the missing implement.md blob was resolved from the pinned Spec Kit tree. All 52 rows now have matching identities. This establishes tree membership, not exhaustive source semantics. The additional Spec Kit integrations/installer.py row is a source inventory entry, not evidence of a separate runtime qualification. Claude public repository revision is an inventory reference, not a core runtime pin.

The original QT crosswalk covers F01–F130; the following explicit planning-level supplement covers F131–F172 without asserting executable coverage:

| Findings | QT families |
|---|---|
| F131–F136 | QT01, QT03, QT05, QT06, QT14, QT16 |
| F137–F139 | QT08, QT12, QT13 |
| F140–F142 | QT14, QT15, QT16 |
| F143–F148 | QT01, QT09, QT10, QT11, QT16 |
| F149–F152 | QT03, QT06, QT07, QT08, QT13, QT16 |
| F153–F156 | QT08, QT14, QT15, QT16 |
| F157–F162 | QT01, QT05, QT06, QT08, QT09, QT10, QT14 |
| F163–F166 | QT01, QT10, QT11, QT12, QT13, QT16 |
| F167–F172 | QT01, QT08, QT14, QT15, QT16 |

These are proposed traceability refinements, not new accepted requirements. Grouped mappings require individual case refinement. Canonical definitions are concise semantic transcriptions; exact wording of earlier M00–M03 records has not been independently recovered and compared in full. No claim of verbatim transcription or exhaustive semantic verification is made. DOC03–DOC08 membership verified; semantic review remains subject to DOC-M06. All accepted holds and authority restrictions remain unchanged.
