# Reusable project workspace

Copy the contents of [workspace](workspace/AGENTS.md) into the new project's shared home. Start with the facts you have, then replace the example and unset fields. Use the same entry point with an agent or a Markdown editor. Use a single shared copy when onboarding a team.

1. Fill in the project outcome, current state, authoritative issue and decision records, and who can approve work.
2. Adjust the operations and engineering routes to resources that actually exist. Put host-specific launch notes in the operator's local setup. Include configurable model restrictions only for projects that have accepted them.
3. Add one active workstream and a few real source links. Start with one small reviewable task.
4. Run [the evaluation](workspace/evals/README.md) before handing it to someone new.

See [what we kept from the three pilots](PATTERNS.md). This template contains no project snapshots, private paths, tool credentials, or runtime configuration.

Run the optional offline check with Python 3.10 or later:

```sh
python3 check_workspace.py /path/to/project-workspace
```

It checks local Markdown paths and duplicate resource IDs. Verify external permissions and run the behavioral cases separately.
