# Engineering workspace patterns

| Setup | Pattern |
| --- | --- |
| Single repository | Use the existing issue tracker and decision records. Link one checkpoint with the current evidence and next action. |
| Several repositories | Record each canonical remote, repo owner, and release dependency. Before pushing, verify that the effective push URL matches the intended repository. |
| Interrupted agent run | Reconcile the original issue, task and run IDs, worktree, branch, and PR before retrying. Resume the unfinished stage. |
| Release | Record CI, build, deployment, smoke verification, and store status separately. Match evidence to the exact revision, platform, and environment. |
| Agent handoff | Pass the task, scope, acceptance checks, and exact source links. Keep credentials and account settings in the operator's runtime. |

After a workflow change, run the affected evaluation and an unrelated case from a fresh session.
