# Codex Harness

**English** · [한국어](../HARNESS.md)

## Workflow

1. Read `AGENTS.md` and the PRD, architecture and decision records under `docs/`.
2. Divide the change into modules and define the user's requirements and acceptance conditions.
3. Write `phases/index.json`, `phases/<phase>/index.json`, and `stepN.md`.
4. Run `--check` to validate the structure before executing the phase.
5. Use tests and artifacts to determine completion and report the evidence.

Each step must be understandable in an independent session. Specify the required inputs, interfaces, scope, executable acceptance conditions (AC), and concrete prohibitions. A later step reads the previous step's artifacts directly.

Completed phase documents are development history. The executor owns phase status. Use the PRD, architecture, usage docs and current tests to determine present behavior. Add a new phase for new work.

## Index format

```json
{
  "project": "OCI-Lenz",
  "phase": "example-phase",
  "steps": [
    {
      "step": 0,
      "name": "example-step",
      "status": "pending",
      "ac": [["python3", "-m", "unittest", "discover", "-s", "tests", "-v"]]
    }
  ]
}
```

ACs are arrays of argv arguments. The executor runs each command from the project root with the **parent process's permissions**. Review these trusted repository commands before running a phase. `--check` validates structure. Step numbers start at 0 and must be consecutive. Each step needs at least one AC. The top-level index uses `{"phases":[{"dir":"example-phase","status":"pending"}]}`.

## Execution

```sh
python3 scripts/execute.py 0-harness-check --check
python3 scripts/execute.py 0-harness-check --timeout 1800
```

The harness sends the prompt to `codex exec --sandbox workspace-write --ephemeral` on stdin. The installed Codex login and approval policies apply. Access to external credentials, networks or otherwise restricted capabilities follows those approval policies. The harness requires a Git repository. Git initialization, branch changes, commit and push are separate actions. The harness exposes no `--push` option.

Each invocation uses a new session and passes `AGENTS.md`, `docs/*.md`, previously completed steps and the current step instructions. A step is complete only when the agent returns `completed` and every AC exits 0. The executor retries failures, timeouts and invalid results up to three attempts in total. It sends only AC exit codes and generic errors to the next attempt. A `blocked` step ends the run. Exit codes are 0 for success, 1 for failure and 2 for blocked. Completed steps are skipped on resume. Run their AC commands directly to recheck them.

`stepN-output.json` stores only per-attempt status and AC exit codes. The harness suppresses raw stdout and stderr. A temporary final-response file accepts only the status enum and is deleted at the end of the invocation. Keep secrets out of prompts because Codex and its tools have their own storage behavior.

## Recovery

To retry a failed step after fixing the cause, set its status to `pending` and clear `error_message`, `blocked_reason`, and any previous completion timestamp. If a forced stop leaves `.executor.lock`, confirm the executor has exited before removing it. Run one phase at a time in a worktree.

When live OCI access is unavailable, run synthetic phases and track live validation separately.

## References

- [Codex non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)
- Check `codex exec --help` for sandbox mode, ephemeral execution, output schema and stdin support.

<a name="독립-브랜치-검증"></a>
## Independent branch verification

Install with `pip install .` in a fresh virtual environment without a shared editable install. Editable installs can resolve missing modules from another worktree. Check the actual paths of all loaded `oci_lenz.*` modules. Run the packaged CLI outside the checkout to generate a sample and XML. Use CI results for the exact commit when assessing merge readiness.
