# Native lifecycle integration

Spec Kit v1.3.0 upstream manifests `extensions/git/extension.yml`, `extensions/agent-context/extension.yml` and `workflows/speckit/workflow.yml` were inspected. Native hooks are named before_* and after_*, not pre/post. Extension command hooks are agent-facing and are not independently enforced capability boundaries.

| Native hook | Intended governance action |
|---|---|
| before_specify | QVCH orientation and scope |
| after_specify | Requirements completeness and review pending |
| before_plan | Clarification and unresolved hazards |
| after_plan | Architecture and safety invariants |
| after_tasks | Requirements traceability |
| before_implement | UWH admission and isolated writer verification |
| after_implement | Evidence collection; review pending |
| after_analyze | Record findings and unresolved risks |

The upstream full SDD workflow has explicit review-spec and review-plan gates. Preserve these; add implementation admission and independent acceptance gates in a project overlay after verifying overlay APIs. Do not enable automatic commit hooks. A mandatory command hook is not proof of enforcement by the host. No native extension is installed yet.

Evidence: https://github.com/chrisjones77/honeygrit/actions/runs/50484535793 passed source resolution, UWH smoke test and Spec Kit isolated initialization. Full integration conformance remains pending.
