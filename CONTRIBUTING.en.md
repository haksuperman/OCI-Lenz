# Contributing

**English** · [한국어](CONTRIBUTING.md)

Follow the project rules and requirements. The README covers installation and use. This guide and the documentation describe development tooling and workflow. Track development progress in the phase records. [Project rules](AGENTS.md) · [Requirements](docs/en/PRD.md)

<a name="개발-환경과-검증"></a>
## Development setup and checks

The development harness uses the Python 3.10+ standard library. Install the project dependencies to exercise the SDK adapter tests.

```sh
git clone https://github.com/haksuperman/OCI-Lenz.git
cd OCI-Lenz
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e .

python -m unittest discover -s tests -v
python scripts/execute.py 0-harness-check --check
```

The tests and the phase structure check run without Codex sign-in or OCI access. Add meaningful tests before implementing new features. SDK adapter tests skip when the OCI SDK is absent, so install dependencies for CI-equivalent validation.

<a name="개발-하네스"></a>
## Development harness

The automated development workflow requires an authenticated Codex CLI.

```sh
python3 scripts/execute.py 0-harness-check --timeout 1800
```

This command invokes Codex. Branches, commits and pushes require explicit action. [Phase definitions, acceptance checks, retries and recovery](docs/en/HARNESS.md) · [Upstream provenance](docs/en/UPSTREAM.md)

<a name="문서-갱신-원칙"></a>
## Documentation updates

- Use the README for the product purpose, features, setup, customer-specific configuration and outputs.
- Keep development status and execution order in the phase records and development history.
- Replace prerelease setup instructions with tested commands when the workflow is verified.
- Document features and examples according to their implementation status.
- Update the Korean and English editions together when behavior changes. Keep command examples, file names and API identifiers aligned.
- Keep OCI credentials and real customer data out of tests, documentation and commits.

<a name="github-공개-전-필수-검사"></a>
## Checks before publishing to GitHub

Write new PR titles and descriptions in Korean. Explain the reason, changes, verification and remaining limitations in Korean. Keep code identifiers, commands, paths, product names and Conventional Commit prefixes as needed.

Review the working tree, untracked files, staged changes and all commits intended for publication before creating a branch, before each push and before opening a PR. Include branch names and PR text in the review.

- Check for customer and contact names, contact details, email addresses, domains, hostnames, real OCIDs, IP addresses, network ranges, authentication settings, keys and tokens.
- Inspect filenames, paths, documentation, fixtures, logs, snapshots and generated output. Include image text and metadata and Draw.io XML labels, IDs, hidden attributes and embedded data.
- Store original customer images, real inventories and diagrams outside the repository. Use clearly synthetic public examples. Keep customer information from reference images out of code and documentation.
- Combine automated searches for strings and secrets with manual image review. Git ignore rules leave tracked files and commit history intact. A search with zero matches is one input to the review.
- Remove findings or substitute synthetic values, then recheck. Review prior commits for the same findings before publishing. Report any information already exposed remotely to the user and discuss remediation such as credential revocation or history changes separately.

Record the scope, methods, findings and items yet to be verified without copying sensitive values. Resolve findings and complete the review before branching, pushing or opening a PR.

For output verification, run the synthetic sample and draw commands. [Usage and examples](docs/en/USAGE.md)
