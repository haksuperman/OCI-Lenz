# OCI-Lenz

**English** · [한국어](README.md)

OCI-Lenz inventories resources in an OCI tenancy using read-only API calls. It combines the Codex Draw.io skill with official Oracle OCI icons to produce editable Draw.io diagrams and PNGs. You can supply reference images to guide composition.

```text
Local OCI API profile → Python SDK collection → Resource snapshot
                                   ↓
       AI + Draw.io skill + reference image → Layout JSON
                                   ↓
       Python generator + official OCI icons → Editable Draw.io
                                   ↓
       Draw.io Desktop CLI → PNG
```

## 1. Install

Install Git and Python 3.10 or later. The repository includes the official OCI icons, the default reference image, and the Draw.io skills. Install Draw.io Desktop for PNG export. [Draw.io Desktop downloads](https://github.com/jgraph/drawio-desktop/releases)

Run the following on macOS or Linux. If `python3 --version` reports a version older than 3.10, use the executable for a supported version to create the virtual environment, for example `python3.12 -m venv .venv`.

```sh
git clone https://github.com/haksuperman/OCI-Lenz.git
cd OCI-Lenz

python3 --version
python3 -m venv .venv
. .venv/bin/activate

python -m pip install .
python -m pip check
```

In a new terminal, run `. .venv/bin/activate` from the repository root. If you intend to edit the code and run it in place, install with `python -m pip install -e .`.

If OCI-Lenz cannot find Draw.io Desktop, set `DRAWIO_BIN` to its executable. Headless Linux needs Xvfb for PNG export. [Platform setup and troubleshooting](docs/en/ONBOARDING.md)

### Install on Windows with PowerShell

```powershell
git clone https://github.com/haksuperman/OCI-Lenz.git
Set-Location OCI-Lenz

py -3 --version
py -3 -m venv .venv

.\.venv\Scripts\python.exe -m pip install .
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\oci-lenz.exe --help
```

Use the following PowerShell commands to generate an editable diagram from synthetic data. Windows PNG export still needs validation. [Validated environments](docs/en/ONBOARDING.md#지원-검증-범위)

```powershell
$sampleDir = Join-Path $HOME 'oci-lenz-work\sample'

.\.venv\Scripts\oci-lenz.exe sample `
  --output "$sampleDir\inventory"

.\.venv\Scripts\oci-lenz.exe draw `
  --snapshot "$sampleDir\inventory\snapshot.json" `
  --output "$sampleDir\diagnostic" `
  --no-ai `
  --no-png
```

## 2. Run a synthetic example

Use this macOS or Linux smoke test to check the installation. `--no-ai` creates a local diagnostic layout without an OCI profile or AI sign-in.

```sh
sample_dir="$HOME/oci-lenz-work/sample"

oci-lenz sample \
  --output "$sample_dir/inventory"

oci-lenz draw \
  --snapshot "$sample_dir/inventory/snapshot.json" \
  --output "$sample_dir/diagnostic" \
  --no-ai
```

Open the results in `$HOME/oci-lenz-work/sample/diagnostic/`. Add `--no-png` to `draw` if Draw.io Desktop is not installed and you want to test `.drawio` generation.

## 3. Connect an AI provider

To use Codex, install the Codex CLI and sign in with your own account. If you omit `--model`, OCI-Lenz uses your local Codex configuration. [Codex and AI setup](docs/en/ONBOARDING.md#3-본인-ai-연결과-진단)

```sh
codex login
codex login status

oci-lenz doctor \
  --ai-provider codex

oci-lenz draw \
  --snapshot "$HOME/oci-lenz-work/sample/inventory/snapshot.json" \
  --output "$HOME/oci-lenz-work/sample/ai-diagrams" \
  --ai-provider codex
```

For OpenAI API access, provide `OPENAI_API_KEY` through your local secret manager and replace `YOUR_API_MODEL` with a model that supports image input and structured output. `doctor` checks local prerequisites without calling OCI or an AI model.

```sh
oci-lenz doctor \
  --ai-provider openai \
  --model YOUR_API_MODEL

oci-lenz draw \
  --snapshot "$HOME/oci-lenz-work/sample/inventory/snapshot.json" \
  --output "$HOME/oci-lenz-work/sample/api-diagrams" \
  --ai-provider openai \
  --model YOUR_API_MODEL
```

## 4. Inventory an OCI environment

Configure your own read-only OCI API signing profile in `~/.oci/config` on the new PC. Use `collect --config-file` if your config file is elsewhere. Replace `READONLY`, `ap-seoul-1`, and `COMPARTMENT_OCID` with your profile name, region and compartment OCID. [OCI SDK configuration](https://docs.oracle.com/en-us/iaas/Content/API/Concepts/sdkconfig.htm) · [OCI permissions](docs/en/IAM.md)

The macOS and Linux example creates a timestamped run directory under `~/oci-lenz-private/`. Both `collect` and `draw` require `--output`. Reusing a directory can overwrite files with matching names.

```sh
(
  set -e

  private_root="$HOME/oci-lenz-private"
  mkdir -p "$private_root"
  run_dir=$(mktemp -d "$private_root/run-$(date +%Y%m%d-%H%M%S)-XXXXXX")

  oci-lenz collect \
    --profile READONLY \
    --region ap-seoul-1 \
    --compartment-id COMPARTMENT_OCID \
    --output "$run_dir/inventory"

  oci-lenz draw \
    --snapshot "$run_dir/inventory/snapshot.json" \
    --output "$run_dir/diagrams"

  printf '%s\n' "$run_dir"
)
```

Find `snapshot.json` and `coverage.json` under `inventory/`. The tenancy-and-date `.drawio` and `.png` files are under `diagrams/`. `draw` defaults to Codex. Add `--ai-provider openai` and `--model` as shown in step 3 if you use the OpenAI API.

Repeat `--region` or `--compartment-id` to select multiple values. Collection reads only the selected combinations and deduplicates repeated values. Check `coverage.json` for failures and successful calls that returned zero results. Store real snapshots, images, and Draw.io files outside the Git repository.

## Layout options

New diagrams use the same display rules for every profile. Each LB or NLB with up to three Backend Sets draws connectors to verified backend resources. At four or more sets, each Backend Set lists its registered IPs. Use `--per-vcn` for one diagram per VCN. [Per-VCN generation and display rules](docs/en/USAGE.md#standard-overview)

`draw` provides the AI with a default reference image created from synthetic data. Store other reference images outside the repository and pass their directory with `--references /path/to/sanitized-images`. Use `--groups` to supply a group JSON file for service panels spanning multiple VCNs. By default the diagram uses OCI compartment membership and observed relationships.

During PNG generation, the AI reviews a masked preview and can propose one revision by default. The app checks connector crossings, overlaps, spacing and resource positions. It records remaining issues as `needs_review` in `visual-review.json`. Set `--review-rounds 0` to skip the visual review. [Layout quality and repeatability](docs/en/USAGE.md#배치-품질과-반복-신규-생성-검증)

Replay a saved layout without another model call.

```sh
oci-lenz draw \
  --snapshot "$HOME/oci-lenz-work/sample/inventory/snapshot.json" \
  --reuse-layout "$HOME/oci-lenz-work/sample/ai-diagrams/skill-layout.json" \
  --output "$HOME/oci-lenz-work/sample/replay"
```

## How diagrams are generated

The AI designs the layout. OCI-Lenz applies it to editable Draw.io XML and uses the Desktop command line to export PNG.

| Component | Role |
| --- | --- |
| Draw.io skill | Provides diagram design instructions to the AI. |
| AI | Uses an alias-only scene and reference images to propose container and resource geometry and routes as JSON. It can also review a masked preview and propose revisions. |
| Python generator | Applies the layout, real names and IPs, and official Oracle icons. It validates API relationships and layout quality and routes orthogonal connectors. |
| Draw.io Desktop | Exports PNG from the generated `.drawio` file. |

The AI response is limited to layout JSON. Shapes, labels and connectors are editable Draw.io objects. The Desktop app may briefly open a window when its export command runs.

## Diagram contents and outputs

The overview shows supported resources from the selected regions and compartments on one architecture page. Each region has its own frame, and the same compartment can span regions. VCN and subnet boundaries stay in the overview. The editable information index provides the collected details.

### Supported OCI services

| OCI Console category | Supported services |
| --- | --- |
| Networking | VCN · Subnet · IGW · NAT Gateway · SGW · Route Table · NSG · LB · NLB · DRG · LPG · RPC · Site-to-Site VPN · CPE · FastConnect |
| Compute | Compute Instance · VNIC |
| Storage | File Storage · Object Storage |
| Oracle AI Database | Base DB (DBCS) · ExaCC · ExaCI (ExaCS) · Exascale · Autonomous AI Database (ADB) · GoldenGate |
| Databases | MySQL HeatWave · PostgreSQL · OCI Cache · NoSQL Database · OpenSearch |
| Developer Services | Kubernetes Engine (OKE) · API Gateway · OCI Functions · Container Registry · DevOps |
| Identity & Security | Regional WAF · Edge WAF (WAAS) |

### Output files

The Draw.io file and main PNG share the stem `<tenancy>_architecture_<YYYYMMDD>`. For example, `example-tenancy_architecture_20261209.drawio` and `example-tenancy_architecture_20261209.png` are a pair. The date is local to the machine running the command. Unsupported filename characters become underscores. A missing tenancy name uses `unknown-tenancy`, and `--redact` uses `redacted-tenancy`.

| File | Contents |
| --- | --- |
| `snapshot.json` | Inventory of collected resources and relationships |
| `<tenancy>_architecture_<YYYYMMDD>.drawio` | Editable diagram with native resources, labels and connectors |
| `<tenancy>_architecture_<YYYYMMDD>.png` | Full architecture image |
| `information-index.png` | Image of the information index |
| `coverage.json` | API status and counts by service |
| `skill-layout.json` | AI layout coordinates and routes for `--reuse-layout` |
| `validation.json` and `visual-review.json` | Relationship and layout checks and AI visual-review results |

Collection excludes bucket, image and file contents, execution variables, VPN shared secrets and device configurations. [Service coverage](docs/en/USAGE.md) · [IAM permissions](docs/en/IAM.md)

Reference images guide composition. Diagrams show relationships supported by OCI responses, and out-of-scope peers appear as unresolved references. Traffic reachability checks, DB Home and database/PDB catalogs, Data Guard, Kubernetes workloads and internal DRG routing policies are outside the current scope. [Database service examples and limits](docs/en/USAGE.md#확장-db-서비스)

Operational outputs contain actual resource names, IPs, CIDRs and backend addresses. Keep customer PNGs, Draw.io files and snapshots outside the repository. Public GitHub examples use synthetic data. `draw --redact` hides names and IPs for sharing. The XML still contains internal identifiers, and PNGs omit embedded XML. AI receives an alias-only view of resources and relationships, along with the reference images explicitly selected for the run.

Large or densely connected environments can require layout adjustments. Validate real customer environments, headless Linux export and the composition of user-provided reference images separately. [Synthetic Draw.io and PNG examples](artifacts/ai-quality/README.en.md)

## Developer documentation

- [Development and testing](CONTRIBUTING.en.md)
- [Installation, commands and limits](docs/en/USAGE.md) · [First run on another PC](docs/en/ONBOARDING.md) · [OCI permissions](docs/en/IAM.md)
- [Requirements](docs/en/PRD.md) · [Architecture](docs/en/ARCHITECTURE.md) · [Design decisions](docs/en/ADR.md)
- [Draw.io skill provenance](docs/en/SKILLS.md) · [Official icon mappings](assets/oci/SOURCE.en.md)
