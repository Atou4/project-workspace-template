# Patterns for project workspaces

| Project setup | Pattern to reuse | What stays project-specific |
| --- | --- | --- |
| Business and engineering across several repositories | One project entry point can route to business and engineering. Use one current checkpoint per workstream, separate CI/deploy/smoke/store evidence, and grade marketing claims against measured outcomes. Cold starts found outdated state until the checkpoint was linked directly. | Repo release routes, local agent definitions, market approvals, pricing, and actual metrics. |
| A single repository with an existing task board | Existing state and board remain authoritative. Record an orchestrator/worker split and model restrictions in the local runtime when required. A reviewable artifact and an approval are separate. Reconcile the board before trusting a suggested dispatch. | The actual canvas, project decisions, workspace paths, and project-specific Router configuration. |
| Cross-repository engineering and release work | Recover from the existing run, branch, PR, and worktree. Verify checks and dependencies before repeating a step. A board status can unblock work that still needs an owner decision. | Repo-specific branch policy, integrations, individual task details, and authorized provider fallback. |

Use the smallest arrangement that passes the cold-read test. Link to primary records, keep one authority for each fact, use an explicit handoff with its next action, and evaluate from a fresh context. These rules carry across providers. The model profiles, tool settings, and agent installation stay local to each project.
