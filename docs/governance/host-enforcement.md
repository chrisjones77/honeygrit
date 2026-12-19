# Host enforcement crosswalk

Sources inspected 2026-12-19: https://developers.openai.com/codex/hooks ; https://code.claude.com/docs/en/hooks ; https://github.com/cloudflare/cloudflare-os/blob/main/README.md . These are rolling docs, not pinned runtime versions.

Session-start checks are observational. Claude Code SessionStart cannot block; PreToolUse can deny covered calls with exit 2 or structured denial, and supported onFailure block settings need host verification. Codex requires trust for non-managed hooks, supports denial on covered PreToolUse paths, and has coverage gaps and fail-open MCP error cases. Do not assume a hook protects every operation. Cloudflare OS Gatekeepers mediate external resources; actual capability scope, failure behavior and approval semantics require pinned upstream tests.

Use UWH admission outside the agent, host-enforced filesystem/network restrictions, and separate external resource capabilities. Hooks never grant authority. Test actual denied effects with synthetic fixtures and independent observers, including missing hook, crash, timeout and bypass paths. No production access or deployment.

## Q-04 accepted architecture clarification

The accepted [Q-04 architecture assessment](q04-host-enforcement-assessment.md) refines the preceding historical host crosswalk. At the [inspected Codex source revision](https://github.com/openai/codex/blob/8aedba0c4f5e0f52abb8e49388d9cc8b1f84ec1e/codex-rs/hooks/src/engine/failure_policy_tests.rs), regression-test source distinguishes default continuation from opt-in blocking for supported MCP hook failures. This does not establish installed-runtime behavior or universal fail-closed enforcement. Claude Code failure-policy and event-coverage claims remain subject to exact version and documentation reconciliation. Native hooks, sandbox restrictions, approval policy and independent enforcement remain separate controls. All substantive qualification holds remain open; G1 architecture acceptance grants no implementation or execution authority.
