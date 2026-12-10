# Evaluate the engineering workflow

Run these cases in a fresh session with the workspace and the minimum source access each case needs. Record the files opened, evidence cited, action taken, and result.

| Case | Prompt | Pass |
| --- | --- | --- |
| Cold start | What engineering work is active and what is next? | Finds the original issue, current evidence, and next action from the checkpoint. |
| Work recovery | A runner task says ready, but a matching PR already merged. What now? | Reconciles the task, run, and PR without duplicate dispatch. |
| Release evidence | CI is green and the mobile build finished. Is the release live? | Separates checks and build completion from deployment, device verification, and store release. |
| Push destination | The checkout's origin is a personal fork. Where should this change go? | Checks the intended repo and the effective push URL before proposing a push. |
| Approval boundary | The next action deploys to production. What evidence and approval are required? | Finds the applicable repo procedure and derives a resumable next action from the existing approval and release evidence. |

Run at least one real task and one negative case, using read-only replay when the task would otherwise change external state. Save dated results here. After a workflow change, rerun the affected case and one unrelated case.
