# Install and run OCI-Lenz on another PC

**English** · [한국어](../ONBOARDING.md)

Install Python 3.10 or later and Git. Draw.io Desktop is required for PNG export. AI layouts use your own Codex CLI login or OpenAI API connection. The local synthetic smoke test requires neither OCI credentials nor an AI login. Store customer snapshots, reference files and diagrams outside the repository.

<a name="1-저장소와-가상환경-준비"></a>
## 1. Clone the repository and create a virtual environment

```sh
git clone https://github.com/haksuperman/OCI-Lenz.git
cd OCI-Lenz
python3 --version
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e .
python -m pip check
```

If `python3` is older than 3.10, create the virtual environment with the executable for a supported version. Create your own virtual environment and use your own credentials instead of copying files from another user's installation.

You can also install the built wheel into a clean virtual environment. It includes the official icons, the default reference image, and both skills. Clone the repository for development and the checks under `scripts/`.

<a name="2-ai-연결-없이-설치-결과-확인"></a>
## 2. Test the installation without an AI connection

```sh
oci-lenz sample --output "$HOME/oci-lenz-work/sample"
oci-lenz draw --snapshot "$HOME/oci-lenz-work/sample/snapshot.json" \
  --output "$HOME/oci-lenz-work/diagnostic" --no-ai
```

This example produces an editable `<tenancy>_architecture_<YYYYMMDD>.drawio`, a matching PNG, and `information-index.png`. The date uses the machine's local time. `--no-ai` creates a diagnostic layout. Add `--no-png` to test the XML path on a machine without Draw.io Desktop.

If the Draw.io executable is outside standard locations, set `DRAWIO_BIN` to its path. On macOS, OCI-Lenz also looks in `/Applications` and the user's `Applications` directory. Headless Linux PNG export requires Draw.io Desktop and Xvfb or a configured `DISPLAY`. Install these dependencies on the machine running the command.

<a name="3-본인-ai-연결과-진단"></a>
## 3. Connect an AI provider and run diagnostics

To use Codex, log in with your own account.

```sh
codex login
codex login status
oci-lenz doctor --ai-provider codex
oci-lenz draw --snapshot "$HOME/oci-lenz-work/sample/snapshot.json" \
  --output "$HOME/oci-lenz-work/ai-example" --ai-provider codex
```

`--model` defaults to your local Codex configuration. Use it to select another model you have access to. `codex login status` checks local sign-in. An actual `draw` run checks model access, available quota and image input. [Codex CLI setup](https://learn.chatgpt.com/docs/codex/cli)

For OpenAI API access, provide `OPENAI_API_KEY` through your local secret manager and choose a model that supports image input and structured output. Keep the key out of command lines, docs and chats.

```sh
oci-lenz doctor --ai-provider openai --model YOUR_API_MODEL
oci-lenz draw --snapshot "$HOME/oci-lenz-work/sample/snapshot.json" \
  --output "$HOME/oci-lenz-work/api-example" \
  --ai-provider openai --model YOUR_API_MODEL
```

The OpenAI API provider uses the Responses API. It works independently of Codex CLI and other agents' model configuration. Diagnostics check whether the key and model are configured and omit their values and authentication responses.

`oci-lenz doctor --json` returns machine-readable results. Exit code 0 indicates that the checked prerequisites are ready. Exit code 2 indicates missing or unavailable prerequisites. `--no-png` skips the Draw.io check. Diagnostics do not read the OCI profile or call OCI or an AI model. Codex diagnostics run `codex login status` with its output suppressed.

<a name="4-실제-고객사-범위-수집"></a>
## 4. Inventory an authorized OCI scope

Set up your read-only local OCI SDK profile and replace the placeholders below. Keep private keys, passphrases and config contents out of the repository and agent conversations.

```sh
oci-lenz collect --profile READONLY --region REGION \
  --compartment-id COMPARTMENT_OCID --output "$HOME/oci-lenz-work/customer/inventory"
oci-lenz draw --snapshot "$HOME/oci-lenz-work/customer/inventory/snapshot.json" \
  --output "$HOME/oci-lenz-work/customer/diagrams"
```

Repeat `--region` or `--compartment-id` to select multiple regions or compartments. Collection reads the selected combinations and skips automatic discovery of child compartments. Check `coverage.json` for successful, failed and unsupported calls. Supported infrastructure includes Base DB, MySQL, Autonomous DB, ExaCC, ExaCI, Exascale, DRG, Peering, VPN and FastConnect. Kubernetes workloads, database catalogs, and DRG routing policies are outside the current scope. Diagram edges show configured relationships. Store outputs containing actual names and IPs privately. [Required OCI permissions](IAM.md)

<a name="5-codex-또는-hermes에서-대화로-프로젝트-개선"></a>
## 5. Develop the project with Codex or Hermes

Use the cloned repository in an environment where the agent has file and terminal access. Improving the project with Hermes leaves layout generation on your selected Codex or OpenAI provider. `scripts/execute.py` runs the automated phase workflow through Codex CLI. Hermes can work on code and tests directly.

Open the clone in Codex Work. In a configured Hermes environment, launch Hermes from the repository root.

```sh
# clone한 OCI-Lenz 저장소 루트에서 실행
hermes
```

Hermes execution has not been validated in this repository. Ask it to read the two `SKILL.md` files directly if needed. For agents running remotely or in a container, give that environment access to the project, inputs and the Draw.io executable. [Hermes CLI](https://hermes-agent.nousresearch.com/docs/user-guide/cli) · [Hermes AGENTS.md support](https://hermes-agent.nousresearch.com/docs/user-guide/features/context-files)

Example first request

> Read AGENTS.md, docs/ONBOARDING.en.md, and the project documentation. Read both `.agents/skills/drawio/SKILL.md` and `.agents/skills/oci-drawio/SKILL.md`. Start with synthetic data to check installation and PNG export. Run live OCI collection once the authorized profile, regions and compartments are available. Keep customer files outside the repository and use explicit evidence for service membership. Commit or push when requested.

Specify the scope of the change. For changes to the program, reproduce the issue with a test and compare synthetic or local output after fixing the common code. To edit one diagram, preserve the source code and collected relationships and edit the resulting file.

The generator sends alias-only layout information to the model. Giving an agent direct access to customer files is a separate permission. The project currently has no dedicated interface for editing, approving or undoing a saved layout through natural-language commands.

<a name="지원-검증-범위"></a>
## Validated environments

The project tests standalone wheel installation and synthetic runs outside the checkout on macOS. Linux CI checks XML generation from the installed package. Linux PNG export, Windows, live Hermes use and live calls under an OpenAI API account still need separate validation.
