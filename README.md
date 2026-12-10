# Engineering workspace template

Use this GitHub template for one codebase or a group of related repos. Copy the contents of [workspace](workspace/AGENTS.md) into the engineering workspace. Use the same entry point from a Markdown editor or an agent.

1. Add the canonical repo URLs, issue tracker, and owners to the [engineering guide](workspace/ENGINEERING.md).
2. Record the active issue, evidence, and next action in the [checkpoint](workspace/STATE.md). Link accepted decisions from the [decision log](workspace/DECISIONS.md).
3. Verify how CI, deployment, and release work in the actual repos. Start with one small issue and run the [evaluation cases](workspace/evals/README.md) before onboarding someone else.

See [engineering patterns](PATTERNS.md) for how to recover interrupted work and verify releases.

Run the offline check with Python 3.10 or later:

```sh
python3 check_workspace.py workspace
```

Use the target workspace path when validating a copy. The script checks local Markdown links and duplicate resource IDs.
