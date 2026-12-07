# Install and run

**English** · [한국어](../USAGE.md)

For first-time setup and Codex/Hermes project workflows, read [ONBOARDING.md](../ONBOARDING.md). Use `oci-lenz doctor --json` to check prerequisites without OCI/model requests.

Python 3.10+, Git, authenticated Codex CLI, and Draw.io Desktop are required for the full flow. OCI API credentials are only required by collect. Codex authentication is separate from OCI API signing; the app does not manage OAuth or customer accounts.

```sh
git clone https://github.com/haksuperman/OCI-Lenz.git
cd OCI-Lenz
python3 -m venv .venv
. .venv/bin/activate
pip install -e .
oci-lenz sample --output /tmp/oci-lenz-sample
oci-lenz draw --snapshot /tmp/oci-lenz-sample/snapshot.json --output /tmp/oci-lenz-diagram
```

Project skills are available on the next Codex turn. The CLI also loads their pinned instructions explicitly. Default architecture design includes a bundled, independently synthetic composition image. To replace it add `--references /local/sanitized-reference-images`; supplied PNG/JPEGs become AI input. No customer reference pictures are bundled.

The default architecture style invokes the official jgraph Draw.io skill plus
the OCI adapter through the selected model provider. AI designs absolute
rectangles for every container and resource, plus optional edge waypoints.
Helpers apply those coordinates without replacing them with a fixed grid,
import native Oracle icons, apply real local labels, validate the graph and
export the same XML. Invalid geometry is returned to the model for up to two
repairs (three requests maximum); failure never silently switches to a template.
`--no-ai` explicitly uses a deterministic seed for diagnostics only.

## AI authentication on each installation

The default `--ai-provider codex` uses that user's local Codex CLI login:

```sh
codex login
codex login status
oci-lenz draw --snapshot /local/private-output/snapshot.json \
  --output /local/private-diagram --ai-provider codex --model YOUR_CODEX_MODEL
```

Omit --model to use the local Codex model. Architecture uses high reasoning
effort. Each user signs in
independently; the app does not copy OAuth tokens or register accounts. Codex CLI
is needed only for the Codex provider.

For a direct OpenAI Responses API connection, set OPENAI_API_KEY in the runtime
environment using a local secret manager. Do not put literal keys in commands,
project files, snapshots or logs. Choose a vision/structured-output capable
model available to that account:

```sh
oci-lenz draw --snapshot /local/private-output/snapshot.json \
  --output /local/private-diagram --ai-provider openai --model YOUR_API_MODEL
```

OCI_LENZ_AI_PROVIDER and OCI_LENZ_AI_MODEL provide optional non-secret defaults.
The API adapter uses https://api.openai.com/v1/responses with store=false; this
does not change provider retention policies. Reference images go to the selected
provider. Names, OCIDs, IPs and credential/config contents do not: only alias IDs,
relationship kinds, subnet public/private flags and label footprints are sent.
API failures never print response bodies. API live execution requires a user key
and model; the transport adapter is tested with mocks.

The editable information-index page retains all collected addresses and network
configuration. Architecture resource labels show the actual name and observed
representative private/public IPs only. Resources without an observed IP show
their name alone. Network boundaries retain CIDRs. Listener/backend port summaries
and information-index reminders are omitted from the architecture captions.
PNG output includes information-index.png. Replay requires matching inventory
IDs and label footprints; mismatched plans are rejected. Old hint-only layouts
from the retired inventory/service-map modes must be regenerated with the default
architecture renderer. Their original Draw.io files remain editable in Desktop.

The top heading shows tenancy name, selected compartment names and region from
snapshot scope metadata. New collection stores `scope.tenancy_name` and
`scope.compartment_names` using read-only identity APIs. Missing names in older
snapshots or denied lookups display `이름 미확인`, never an OCID or a guessed name.
Recollect to obtain names; draw/replay itself never reads OCI credentials or
requests identity metadata. `--redact` also hides these scope names, and AI
layout requests and masked previews never receive them. The Draw.io file and its
main PNG use `<tenancy>_architecture_<YYYYMMDD>` with the local generation date.
File-name characters that are invalid on supported platforms become underscores.
Missing tenancy names use `unknown-tenancy`, and `--redact` uses `redacted-tenancy`.
Use a separate output directory for each run to retain same-day results.

Default output is one whole-environment architecture canvas, with an editable
Resource information appendix. VCNs and subnets are boundaries inside the same
canvas. Version-3 plans use the AI overview scene, excluding technical
VNIC/NSG/route cards and unknown endpoints belonging only to hidden technical
relations from layout so they do not leave empty lanes or floating labels.
Unresolved LB/backend endpoints remain visible. Native hidden cells and all
evidence are retained. Version-3 layouts replay the saved overview when its
signature matches. Old layout files may also contain retired VCN page geometry.
Local orthogonal routing avoids visible resource content without changing model
placements, and keeps connectors clear of measured container title lines.
Connectors attach to the symbol or caption rather than an oversized invisible
card border. Backend Sets appear as compact editable name tags, preserving
their separate ownership/backend evidence without duplicating the LB icon.
IGW/NAT/Service gateways belonging to the same known VCN are placed together
along one edge with small gaps and content-sized cards. Larger groups can use a
compact grid. This is presentation based on VCN ownership, without a new service
group or a visible grouping frame. Scattered gateway proposals require repair.
Container borders remain traversable; rerender a saved layout to apply routing
fixes without another AI request. This checks geometry, not actual traffic reachability or universal
visual optimality. Sparse/dense, multiple compartments, unresolved targets, long
names and many secondary IPs are regression cases; new layouts still need visual
review before delivery.

Operational cards prioritize an observed primary-VNIC private address and public
address, when recorded; legacy snapshots use an observed representative address
without claiming it is primary. All addresses remain in the information index.
Listener protocol/ports and backend targets remain in the information appendix. New collection
uses GetLoadBalancer for allowlisted listener details and GetVnic primary fields.
Existing snapshots must be recollected for fields not previously stored.
Backend fanout shares a clear trunk only within one Backend Set; native evidence
edges are never merged. Mixed-direction layouts retain individual clear routes.

<a name="standard-overview"></a>
## Standard diagrams and per-VCN generation

New layouts use the same rules for all profiles. Each LB or NLB sits to the left of its Backend Sets. Up to three sets show arrows to uniquely identified backends. At four or more sets, the registered IPs appear inside their sets. Gateway deployments use the same compact layout and name their configured targets, including a uniquely observed Object Storage bucket from a recognized PAR. Collection retains a bucket fingerprint, with the PAR token, path and query omitted. File Systems appear in the compartment outside VCNs, and Mount Targets in their observed subnets. The diagram omits Export cards.

The overview uses OCI region, VCN and subnet styling. RPC peers share one dashed connector, with the neighboring region's network layout mirrored. A confirmed OKE Pod Subnet uses a role line in its header. [OCI Architecture Diagram Toolkit](https://docs.oracle.com/en-us/iaas/Content/General/Reference/graphicsfordiagrams.htm)

```sh
oci-lenz draw \
  --snapshot "$HOME/oci-lenz-private/inventory/snapshot.json" \
  --output "$HOME/oci-lenz-private/diagrams" \
  --per-vcn
```

The command writes one Draw.io and PNG pair under `<output>/<region>/<vcn>/`. For an unredacted run, each folder contains a scoped `snapshot.json` that can be used with its own `--reuse-layout` in a separate draw command. Replaying a compatible earlier layout preserves its original presentation. Draw again without `--reuse-layout` to apply the current standard.

## Service presentation and visual review

Use explicit service groups when a business service spans multiple VCNs. The app
does not infer business ownership from resource names. Without group metadata it
keeps API-compartment grouping and evidenced backend flow. Store customer group
files outside the repository. Example local JSON:

```json
{"groups":[
  {"label":"Service A","vcn_ids":["VCN_OCID_1","VCN_OCID_2"]},
  {"label":"Shared services","role":"shared","vcn_ids":["VCN_OCID_3"]}
]}
```

Pass --groups /local/service-groups.json to draw. Resource membership and API
evidence are preserved; duplicate/unknown VCN assignments are rejected. Supply
the same group file on replay. Resource names and details are stored in the
resource shape's own editable text, not separate text boxes. Select the resource
and edit its label in Draw.io; dragging the resource carries the symbol and text
together. Names are bold; observed IP labels
are smaller and muted. Unicode-aware measurement computes card heights.

Fresh architecture generations with PNG output run model visual review by
default. A separately rendered preview masks names, addresses and group labels
while preserving geometry/text footprints. PNG textual metadata and embedded XML
are rejected. The model sees the preview plus the selected reference images and
may revise the complete overview geometry. Every revision undergoes evidence,
clipping and overlap validation. --review-rounds 1 (default) permits one revision
and a final inspection; 2 permits two revisions. Remaining issues are recorded
as needs_review in visual-review.json, not reported as a pass. Human acceptance
is still required for subjective quality.

--review-rounds 0 explicitly disables visual review. --no-ai, --no-png and saved
layout replay make no additional review calls. Review adds model latency/cost
and requires Draw.io Desktop for the masked preview. Original customer images
and unmasked customer output PNGs are not automatically uploaded.

```sh
oci-lenz draw --snapshot /tmp/oci-lenz-sample/snapshot.json --output /tmp/oci-lenz-repeat \
  --reuse-layout /tmp/oci-lenz-diagram/skill-layout.json
oci-lenz collect --profile READONLY --region REGION \
  --compartment-id COMPARTMENT_OCID --output /local/private-output
oci-lenz draw --snapshot /local/private-output/snapshot.json \
  --references /local/reference-images --output /local/private-diagram
```

Set `--config-file /path/to/config` on collect when needed. Collection is scoped by region and explicitly selected compartments, with no VCN selection/filter. All supported resources returned for those compartments are retained, including instances with no observed VNIC and references to networks outside the selected compartments. Repeat `--region` and `--compartment-id` to explicitly select multiple regions and compartments. Collection visits only the Cartesian product of those selections; duplicate arguments are collected once. Their snapshots are combined before relationship resolution; references outside that set stay unresolved. No automatic tenancy-wide crawl. An attached VNIC is fetched to establish instance relationships. Profile keys/passwords are read by the SDK only.

Default output is an operational customer diagram: actual names, observed private
and public VNIC addresses (including secondary VNICs), LB addresses, backend
endpoints, network CIDRs and route destinations are retained. Keep all real
snapshots, Draw.io files and PNGs outside Git. The collector stores only needed
fields; older snapshots lack public IP/LB/CIDR fields and must be recollected to
add them. Missing addresses are never inferred. Names/IPs are applied locally;
Codex still receives only alias IDs, types and relationship structure.

For a separate sharing PNG, explicitly use `draw --redact`: visible names, IPs,
group names and non-default route destinations are hidden. This is not a complete
anonymizer for Draw.io XML: cell IDs still contain internal identifiers. PNGs
never embed XML. GitHub examples must use synthetic data and undergo publication
review; do not publish customer-derived files merely because --redact was used.

`draw` writes the tenancy-and-date Draw.io and PNG pair, `information-index.png`, `coverage.json`, `validation.json` and `visual-review.json`. An AI layout also writes `skill-layout.json`. Both PNGs are exported from the same XML. The `architecture_file` field in `validation.json` identifies the Draw.io file for that run.

## Draw.io on servers

Set `DRAWIO_BIN` to the Draw.io Desktop executable. macOS's standard installation is detected automatically. On Linux install the Draw.io Desktop package and Xvfb using the server's package manager. When no DISPLAY is set and `xvfb-run` is available, the exporter wraps Desktop with it. Do not disable the Electron sandbox. Linux server execution has not yet been exercised in this repository's validation.

## Diagnose

The draw command reports when AI layout starts and when PNG export starts.
Codex layout uses a temporary working directory and a JSON-only subtask with the
pinned skills explicitly provided; no project files or source names are needed
by the child. The default AI timeout is 600 seconds per request;
use `--skill-timeout 900` to allow 15 minutes. A timeout reports the stage without
printing the child command or output. There is no automatic AI bypass. For an
explicit local-only diagnostic run use `--no-ai`; this does not invoke Codex.
After a successful layout, `skill-layout.json` can be reused to retry PNG export
without another model call. PNG export still has a 120-second limit per page.

Run `python3 -m unittest discover -s tests -v`, `codex login status`, and `"$DRAWIO_BIN" --help` locally. Child output is suppressed to avoid persisting sensitive data; errors report only their class. SDK API failures are summarized in coverage by service/API/status, not raw exception text. A partial snapshot is still usable; coverage must be checked. Reuse a saved layout to avoid another model call. `--no-png` retains XML without requiring Desktop.

Current limitations: real OCI access and user reference-image style acceptance require their respective inputs; complex and large graph layouts need further visual evaluation. Backend Sets are logical name tags. Public/private subnet containers use VCN visual grouping. The model preserves all subnet associations even though a multi-subnet LB is placed once, in its first subnet.

## Synthetic architecture overview

```sh
python3 -m oci_lenz sample --scenario overview --output /tmp/oci-lenz-overview
python3 -m oci_lenz draw --snapshot /tmp/oci-lenz-overview/snapshot.json --output /tmp/oci-lenz-overview
python3 -m oci_lenz draw --snapshot /tmp/oci-lenz-overview/snapshot.json \
  --reuse-layout /tmp/oci-lenz-overview/skill-layout.json --output /tmp/oci-lenz-replay
```

This independently synthetic scenario contains two compartments and three VCNs.
The architecture canvas uses neutral region/compartment frames and orange dashed
network boundaries, with container sizes calculated from their contents. API
compartment membership controls VCN grouping; application service groups are not
guessed. A VCN without compartment metadata is grouped in an unspecified alias
compartment. Related resources from other compartments remain in their evidenced
network location. Dense cross-container edges may still need manual refinement.
The saved card layout reproduces XML exactly; PNG bytes may depend on Desktop and
fonts. No customer images or identifying text are bundled or required by this example.
Reference images passed with `--references` go to Codex, so sanitize them first;
the customer originals supplied in chat have not been passed to a child model.

## Explicit presentation groups

All diagrams use the architecture renderer. The former inventory/service-map
rendering styles and their ordering-hint AI adapter have been removed. The
`sample --scenario service-map` fixture remains as independently synthetic input
for explicit cross-VCN presentation groups; it uses the current renderer:

```sh
oci-lenz sample --scenario service-map --output /tmp/oci-lenz-explicit-groups
oci-lenz draw --snapshot /tmp/oci-lenz-explicit-groups/snapshot.json \
  --output /tmp/oci-lenz-group-diagram
```

Optional snapshot presentation metadata declares user-controlled service groups:

```json
{"presentation":{"groups":[
  {"label":"Example service","vcn_ids":["synthetic-vcn"]},
  {"label":"Shared services","role":"shared","vcn_ids":["synthetic-shared-vcn"]}
]}}
```

Groups are presentation metadata, not OCI resources or discovered application
semantics. The collector does not infer service membership. Without groups,
VCNs are automatically grouped by their API compartment IDs; unmatched VCNs in a
partial mapping also fall back to compartment groups. Explicit `--redact` outputs
alias group names as well as resource names. Normal diagrams group by API
compartment, VCN and subnet; services are never inferred.

The overview keeps editable technical cells and every relationship in XML but
hides VNIC/NSG/route-table shapes and technical edges.
The LB-to-Backend-Set display arrow expresses ownership while the XML source and
target retain the API evidence direction (`BackendSet.lb_id`). Backend arrows
represent configured targets, not proven traffic. Dense edges can still
share segments and may require editing. No DB or WAF resources are added from a
picture. Unknown targets remain visible. The fixture is independently synthetic;
no customer image is sent to the child Codex process.

Label wrapping prefers spaces and name separators before breaking identifiers.
LB ownership branches share a corridor when their evidenced Backend Sets sit
below the LB, while native API edge endpoints remain unchanged. Layout prompts
request compact containers, but new model outputs still require visual review.

## Synthetic topology regression matrix

`sample --scenario` also accepts long-names, dense, fanout, cross-compartment,
unresolved and empty. These are independent synthetic inventories, with no
inferred service groups. Run all diagnostic renders and PNG exports serially:

```sh
python scripts/validate_scenarios.py --output /tmp/oci-lenz-topology-matrix
python scripts/validate_scenarios.py --case long-names --ai --output /tmp/oci-lenz-topology-ai
# Actual AI designs at several scales; consumes the current user's model quota.
python scripts/validate_scenarios.py --ai --case basic --case overview --case fanout --case dense --output /tmp/oci-lenz-quality
# Revalidate unchanged passing cases without another model call.
python scripts/validate_scenarios.py --ai --resume --case basic --case overview --case fanout --case dense --output /tmp/oci-lenz-quality
```

The default matrix uses the deterministic diagnostic seed, not AI design.
`--ai` explicitly invokes the configured Codex model and visual review.
`matrix-report.json` records resource counts, validation, exact XML replay,
PNG dimensions and visual-review status. It also saves each snapshot's
`coverage.json`, artifact SHA-256 hashes and native label/vector counts. PNG
checks include complete chunks/CRC, decompressed scanlines and absence of textual
or embedded diagram metadata. Inspect PNGs separately for quality.
The runner continues after a failed case and saves each completed result.
Exit code 1 means at least one case failed or still needs visual review; diagnostic
passes are explicitly `diagnostic_pass`, never AI acceptance. `--skill-timeout 900`
sets each model-attempt timeout. Failed reports contain only error type/exit code,
not raw model responses; rerun the individual `draw` command for local guidance.
`--resume` revalidates replay and hashes against the same synthetic snapshot and
AI/diagnostic mode before reuse. Changed or failed cases run again. It does not
silently adopt a diagnostic layout as an AI-generated result.
Long container titles contribute an alias-only `header_height` footprint so
children cannot occupy the title area. Information-index rows wrap and grow;
clipped/overlapping rows are rejected. Changed footprints require a new layout.

Diagnostic matrix success certifies structure, bounds and replay, not aesthetic
quality. Dense or mixed-direction fanout may still have crowded/crossing lines
and requires AI and human visual review. Empty snapshots display a coverage
reminder rather than claiming that collection succeeded with zero resources.

Plans generated before container header footprint metadata was introduced must
be regenerated. Reuse never silently changes an incompatible saved placement.

Saved real-AI synthetic examples and their inspection notes are in
[`artifacts/ai-quality`](../../artifacts/ai-quality/README.md). `accepted` records a
model's judgment of that particular preview, not a guarantee for every inventory.

## DRG and peering scope

Collection includes scoped DRGs, DRG Attachments, Local Peering Gateways (LPG) and
Remote Peering Connections (RPC). `ListDrgAttachments` explicitly requests ALL
attachment types; the SDK default is VCN-only. `network_details.id/type` take
priority over deprecated VCN attachment fields. Permission failures and successful
empty lists remain distinct coverage records. Shared SDK pagination/retry applies.

The graph preserves attachment → DRG/network and peer_id relationships with API
field evidence. It does not infer a direct VCN-to-VCN relationship or traffic
reachability. Only resources returned for selected compartments are resolved;
remote regions/tenancies/compartments are never fetched automatically. An API
reports PEERED but omits the peer ID → the peer remains explicitly unknown.
Other attachment network types (beyond VCN/RPC/IPSec-tunnel/VirtualCircuit) are retained as references and recorded as
unsupported endpoints; DRG route-policy evaluation is not implemented. DB catalog/PDB/Data Guard and Kubernetes workloads remain follow-up scope. IAM policies are never changed.

DRG and RPC use official native toolkit icons; LPG uses the native official architecture routing symbol with its name below the icon.
Attachment names/cards/frames are omitted from all diagram pages. Direct DRG
links retain exact Attachment API-field provenance in native edge metadata and
the original snapshot. Peering state and peer region stay in the information
appendix. Source collection/coverage are unchanged. Older snapshots without
network data still render without invented connections.

```sh
oci-lenz sample --scenario network-peering --output /tmp/oci-lenz-network-sample
oci-lenz draw --snapshot /tmp/oci-lenz-network-sample/snapshot.json --output /tmp/oci-lenz-network-diagram
# Explicit diagnostic run without model calls:
oci-lenz draw --snapshot /tmp/oci-lenz-network-sample/snapshot.json --output /tmp/oci-lenz-network-diagnostic --no-ai
```

This independently synthetic case includes cross-compartment attachments, two
known LPG endpoints and an unresolved remote RPC. For semantics/permissions see
[Oracle SDK](https://docs.oracle.com/en-us/iaas/tools/python/latest/api/core/client/oci.core.VirtualNetworkClient.html)
and [Core IAM reference](https://docs.oracle.com/en-us/iaas/Content/Identity/Reference/corepolicyreference.htm).

## Oracle Base Database Service

The collector supports VM./BM. Base DB shapes through scoped ListDbSystems and
per-system ListDbNodes using the shared pagination/retry/coverage wrapper.
VM.BaseDB.x86 and older VM shapes are accepted. Legacy Exadata.* systems use a
distinct exadata_db_system kind; unknown shapes are recorded unsupported. No DB Home, logical database/PDB, Data Guard or database
connection is queried. Additional database infrastructure platforms are described
in the expanded DB service section below.

Default architecture: ONE official DB System icon, the actual System Display Name,
and observed client Node IPs. Two-node systems show both addresses. Node hostname
cards and backup addresses are not shown on the overview. If network reads fail,
no IP is fabricated. Client/backup VNIC and NSG/subnet relations stay in the minimal
snapshot, native XML and information appendix. A backend to
an observed Node may visually connect to its owning System; its physical target
ID and API relation are retained and validated in XML. This is aggregation, not
an inferred application flow or traffic reachability result.

```sh
oci-lenz sample --scenario base-database --output /tmp/oci-lenz-base-db
oci-lenz draw --snapshot /tmp/oci-lenz-base-db/snapshot.json --output /tmp/oci-lenz-base-db-diagram
```

The independent synthetic example has one two-node System, distinct client/backup
networks and an explicit LB backend to a DB Node. `--no-ai` remains available for
diagnostic rendering. [Oracle Base DB shapes](https://docs.oracle.com/en/cloud/paas/base-database/guide/dbs-about.html)
and [IAM requirements](https://docs.oracle.com/en/cloud/paas/base-database/guide/policy-details.html)
are separate from any deployment/IAM changes; this app performs neither.

<a name="ipsec-vpn"></a>
### Site-to-Site IPSec VPN

The collector records CPEs, IPSec connections and their tunnels in the selected scope. The overview shows the connection, and the inventory retains observed tunnel status and routing information. Out-of-scope CPEs/DRGs and unavailable tunnel details remain unresolved. `UP` is a configuration state. Collection omits shared secrets and device configuration.

```sh
oci-lenz sample --scenario ipsec-vpn --output "$HOME/oci-lenz-validation/ipsec-vpn"
oci-lenz draw --snapshot "$HOME/oci-lenz-validation/ipsec-vpn/snapshot.json" --output "$HOME/oci-lenz-validation/ipsec-vpn/diagrams"
```

<a name="drg-직접-연결과-배치"></a>
### Direct DRG links and placement

The diagram connects the DRG to the network endpoint recorded by each Attachment. The attachment ID and API fields survive in edge metadata. Where the same endpoints already have an RPC ownership edge, one visible edge can carry both sources of evidence. Attachment boxes, names and boundaries are omitted on both pages. Existing snapshots still work. Regenerate older attachment-based layouts without `--reuse-layout`.

The first region places VCNs left of the DRG and VPN connections to its right. The adjacent region exchanges the two sides. Remote Peering stays above the DRG. Unknown and out-of-scope endpoints stay unresolved. `validation.json.routing_quality.network_edge_crossings` counts contacts or crossings. `network_overlap_length` measures shared length in page units. Shared endpoints and inverse references to the same endpoints are excluded. Check `validation.json` for routing quality. If all AI candidates fail geometry checks, the CLI reports the rejection and uses the standard local layout.

```sh
oci-lenz sample --scenario drg-centered --output "$HOME/oci-lenz-validation/direct-drg"
oci-lenz draw --snapshot "$HOME/oci-lenz-validation/direct-drg/snapshot.json" --output "$HOME/oci-lenz-validation/direct-drg/diagrams"
```

<a name="ipsec-vpn-내부-터널-표시"></a>
### IPSec VPN connection view

Each IPSec connection uses one editable VPN box. Observed API relationships connect DRG → VPN → CPE. Tunnel details remain in the inventory. Check `coverage.json` to distinguish failed and empty listings.

### FastConnect

Read Virtual Circuits, Cross-Connect Groups and Cross-Connects in the selected region and compartment. The FastConnect branch sits beneath its DRG and uses the official SVG. Links come from `gateway_id` and physical mapping IDs, with ports inside their observed group. A public circuit without a DRG stays independent. Missing provider-managed references remain unresolved. The index retains BGP status, VLAN and speed, while the overview shows names and observed customer and Oracle peering IPs. Collection excludes MD5 keys, MACsec and device settings, LOAs and provider keys. VPN-over-FastConnect correlation and BGP route analysis are outside scope.

```sh
oci-lenz sample --scenario fastconnect --output "$HOME/oci-lenz-validation/fastconnect"
oci-lenz draw --snapshot "$HOME/oci-lenz-validation/fastconnect/snapshot.json" --output "$HOME/oci-lenz-validation/fastconnect/diagrams"
```

<a name="배치-품질과-반복-신규-생성-검증"></a>
## Layout quality and repeatability

`validation.json` reports measured crossings, overlap, card/title intrusion, spacing, detours and excess space under `layout_quality`. Compare `loss` only across candidates with the same snapshot and label footprint. Lower is better. Revisions must improve loss without increasing ambiguous crossings, overlap, intrusion or diagonal segments. Review records the initial and final metrics and decisions in `visual-review.json`. The default budget is one revision, configurable with `--review-rounds 0/1/2`. Measured issues produce `needs_review` even if the model accepts the preview. Replays and diagnostic modes still run code validation.

The repeatability runner makes fresh layouts for the same snapshot. Compare per-run Draw.io, PNG and JSON with `repeatability-report.json`. Use `--case dense` or `--case fanout` for denser examples. The default is three runs and the supported range is 2–10. A failure or a remaining review requirement returns a nonzero exit code. `--no-ai` is a structural diagnostic.

Metrics include unused space, container and card sizes, alignment and observed LB/backend flow. `design_feedback` uses alias IDs and suggested sizes without changing geometry. New layouts follow common connector rules. `connector_rule_version` identifies the rules used, and `connector_alignment_errors` reports replayed geometry that fails a rule. Regenerate without `--reuse-layout` to apply new geometry constraints.

```sh
python scripts/validate_repeatability.py --case fastconnect --repeats 3 \
  --output /tmp/oci-lenz-repeatability
```

<a name="확장-db-서비스"></a>
## Extended database services

The standard collector supports MySQL, Autonomous DB, ExaCC, ExaCI and Exascale. Use `oci>=2.191,<3`. API failures stay in coverage and unrelated calls continue. Search comparison applies to its existing resource types.

| Service | Collection and presentation |
| --- | --- |
| MySQL | DB System list and `GetDbSystem` subnet, NSG, IP, port, version, HA and HeatWave status. Retain the listed system if detail fails. |
| Autonomous DB | Serverless and Dedicated DBs, Container DBs, Autonomous and Cloud Autonomous VM Clusters, and legacy Autonomous Exadata Infrastructure. Use observed private endpoint IP and exact parent IDs. |
| ExaCC | Infrastructure, VM Cluster, network client/backup/SCAN and scoped DB Nodes. On-premises networks retain their actual identity. |
| ExaCI | Cloud infrastructure and VM Cluster, DB Node/VNIC, client/backup subnet and NSG, and observed SCAN `GetPrivateIp` addresses. Legacy Exadata DB Systems remain a separate kind. |
| Exascale | Exadb VM Cluster and Storage Vault, DB Node/VNIC and client/backup network. Preserve vault references from supported clusters. |

The overview shows actual names and observed client IPs under the owning system or cluster. The information index retains node/VNIC details, backup addresses, ports, version and state. Failed SCAN lookups leave addresses unknown. Public Autonomous DB connection strings and parent subnets do not imply private endpoint placement. Match a configured backend only to a uniquely observed endpoint within its LB VCN. A displayed edge can terminate at a DB Cluster while `ociEvidenceTarget` preserves the original Node.

The bundled library supplies Oracle MySQL, Autonomous and Exadata art. Exadb VM Cluster reuses the Exadata icon, and vault and on-premises network entries use editable tags. Infrastructure and cluster links use parent IDs. Collection excludes database and SSH credentials, wallets, connection strings, tags, contact or device configuration, SQL, catalogs, Data Guard, replication channels, individual HeatWave nodes and physical Exadata servers. ExaCC network listings use the selected compartment and parent infrastructure ID. Exact parents collected in another selected compartment resolve after merge. Dedicated ADB ownership references come from API fields. Replaying a matching layout preserves geometry and recalculates routes. Matrix runs without AI are structural diagnostics. Use `draw --no-ai --no-png` for XML checks without Draw.io Desktop.

```sh
oci-lenz sample --scenario mysql --output /tmp/oci-lenz-mysql
oci-lenz draw --snapshot /tmp/oci-lenz-mysql/snapshot.json --output /tmp/oci-lenz-mysql/diagrams
python scripts/validate_scenarios.py --case mysql --case autonomous-db --case exacc --case exaci --case exascale --output /tmp/oci-lenz-db-validation
```

## Network Load Balancer (NLB)

`collect` reads Network Load Balancers, listeners, backend sets and registered backends. The diagram retains the observed single subnet and NSG relationships, shows observed IPs, and uses the official general LB glyph. Ports and listener/backend details are in the index. Exact Instance and Private IP OCIDs take precedence when observed. IP-only registrations resolve only to a unique observed endpoint within the NLB VCN. Unresolved registrations retain their observed reference. Recollect older snapshots to obtain Private IP OCIDs. The topology describes configuration.

```sh
oci-lenz sample --scenario network-load-balancer --output /tmp/oci-lenz-nlb
oci-lenz draw --snapshot /tmp/oci-lenz-nlb/snapshot.json --output /tmp/oci-lenz-nlb/diagrams
python scripts/validate_scenarios.py --ai --case network-load-balancer --output /tmp/oci-lenz-nlb-validation
```

## Regional Web Application Firewall (WAF)

Selected Regional WAF policies appear outside VCN and subnet boundaries using the official WAF icon. The edge leads to the LB identified by `load_balancer_id`, resolved after merging all selected scopes. Out-of-scope LBs stay unresolved. Policy IDs are retained as minimal metadata. Rules, logs, credentials and raw policies are excluded. WAF protection edges describe configuration rather than a separate proxy hop.

```sh
oci-lenz sample --scenario regional-waf --output /tmp/oci-lenz-waf
oci-lenz draw --snapshot /tmp/oci-lenz-waf/snapshot.json --output /tmp/oci-lenz-waf/diagrams
python scripts/validate_scenarios.py --ai --case regional-waf --output /tmp/oci-lenz-waf-validation
```

## Edge WAF (WAAS)

`ListWaasPolicies` queries the selected region and compartment. Edge WAF is a global service. The regional frame describes query context and the diagram uses the official WAF icon with the real name. List entries marked `DELETED` skip detail retrieval. Policies whose detail returns `DELETED` are also omitted. Coverage preserves the original list `count` and the per-scope `excluded_deleted_count`. `DELETING` remains eligible. Rendering older snapshots omits deleted policies and their origin relationships. Regenerate layouts containing those policies.

Configured default and selected group origins come from `waf_config.origin` and `origin_groups`. An IP origin resolves to a uniquely observed public LB/NLB or Compute endpoint. Hostnames, private addresses, ambiguous or out-of-scope targets remain editable unresolved tags. DNS, reachability and health checks are outside scope. Detail failure preserves the policy and an unavailable origin. A successful detail response with no selected origin is `not_configured`. The collector discards URI credentials, paths, queries and fragments, as well as headers, certificates and rules. Recollect snapshots marked `waas: unsupported`.

```sh
oci-lenz sample --scenario edge-waf --output /tmp/oci-lenz-edge-waf
oci-lenz draw --snapshot /tmp/oci-lenz-edge-waf/snapshot.json --output /tmp/oci-lenz-edge-waf/diagrams
python scripts/validate_scenarios.py --ai --case edge-waf --output /tmp/oci-lenz-edge-waf-validation
```

<a name="연결선-규칙과-기존-배치"></a>
### Connector rules and saved layouts

New layouts guide unresolved targets toward their source and align parallel branches. Replay keeps geometry and recalculates edge routes. Create a fresh layout when improving placement itself. Review `remote_unknown_targets` and `fanout_misalignment` with the actual parent frames and keep configuration separate from traffic verification.

<a name="백엔드셋-하단-상태-표시"></a>
### Backend-set status labels

When a registration cannot be attached to a verified endpoint, the same Backend Set shows its IP or unresolved status. Empty results, failed listings and older snapshots without listing status have separate labels. Use the existing inventory to generate a fresh layout.

<a name="짧은-경로와-점프-아치"></a>
### Short paths and line jumps

Open arrowheads and consistent line width distinguish paths. Clear independent perpendicular crossings can use a jump arc. Shared segments represent branches from the same observed owner. Crossings near turns or other labels still require review. Quality v4 distinguishes `edge_crossings`, `bridged_crossings` and `unbridged_crossings`. When reviewing a rerendered design, compare length, bends, intrusions, ambiguous crossings and the PNG under the same quality version.

<a name="oci-cache--postgresql--opensearch"></a>
### OCI Cache, PostgreSQL and OpenSearch

The same `collect` call includes these managed services and records List/Get success, empty results and failures in coverage. The overview shows the official icon, name and a representative observed IP. The index retains other addresses.

- OCI Cache uses cluster summaries/detail, subnet and primary/replica/discovery IPs. It reuses Oracle's NoSQL service glyph while preserving its own kind and relationships.
- PostgreSQL uses DB System network details and `GetConnectionDetails` primary/reader/instance IPs. Observed network details remain if the connection detail fails.
- OpenSearch uses cluster subnet/VCN/NSG fields and observed Search/Dashboard IPs.

Collection omits DNS resolution, invented data-node Compute instances and unevidenced service connections. Use `sample --scenario managed-data`, `oci-cache`, `postgresql` or `opensearch` for synthetic tests.

<a name="oci-cache-공식-심벌--nosql"></a>
### Official Cache glyph and NoSQL

Cache and NoSQL use official library entry 46. Regenerate saved Cache layouts based on the former tag dimensions. NoSQL `ListTables` needs `inspect nosql-tables`. The collector stores table OCID, name, compartment and lifecycle. It excludes schema, DDL, rows, indexes, usage and replication. Tables appear in their owning compartment outside VCN/subnet frames and have no invented IP or service gateway edge. Test with `cache-nosql`, `nosql` and `nosql-only`.

<a name="object-storage--container-registry--devops"></a>
## Object Storage, Container Registry and DevOps

The current `collect` command inventories buckets, Container Registry repositories, DevOps projects, code repositories, build/deploy pipelines and deployment environments. It shows official icons and names in the owning compartment outside VCNs. DevOps edges represent observed project membership. The collector excludes contents, source code, variables, logs, execution detail and stage or deployment target detail. `GetBucket` failure keeps the listing name with `identity_status=list_summary`. If namespace lookup fails, the bucket listing is `skipped`. Use `regional-services` and `regional-services-only` for synthetic validation.

## OCI GoldenGate (OCIGG)

List and detail APIs supply deployment name and observed private/public IPs. Use the customer VCN private endpoint subnet for the placement. Detail failure preserves observed summary details, with `detail_status=unavailable` and `nsg_status=unavailable`. Successful detail distinguishes omitted NSGs (`not_reported`) from an empty list (`ok`). Collection excludes DB connection configuration, credentials, replication processes, source/target flows and data. Recollect to add GoldenGate resources to an existing inventory.

```sh
python scripts/validate_scenarios.py --ai --case goldengate --output /tmp/oci-lenz-goldengate
```

<a name="file-storage--api-gateway--oci-functions"></a>
## File Storage, API Gateway and OCI Functions

The standard collector uses the same region, compartment and local profile. Recollect older snapshots for these resources. [IAM permissions](IAM.md#file-storage--api-gateway--oci-functions)

- File Storage reads file systems and mount targets by availability domain, with exports joined by export set ID. Mount targets use their observed subnet. File systems sit outside VCNs. Export options/paths and inferred client mounts are excluded.
- Functions reads application/function membership and actual application subnet and NSG IDs. Multi-subnet resources appear once using a stable anchor. Collection excludes code, environment, images, config and invocation URLs.
- API Gateway reads observed gateway IP/subnet/NSG, deployment ownership and configured Function or HTTP targets, including Dynamic Routing choices. HTTP retains safe host/port fields. It omits credentials, paths, queries, headers and policies. The graph connects a uniquely observed private endpoint in the gateway VCN or a uniquely observed public endpoint. Other references remain unresolved without DNS.

Successful empty listings remain distinct from failures. Availability-domain failure can skip file-system and mount-target lists while export listing is independent. Detail failure preserves the summary and exposes `detail_status`, `backends_status` or `address_status`. File Storage, Functions and Gateway use official icons. Mount Target reuses the File Storage icon. Deployments use editable tags. Export evidence remains in the inventory.

- [IAM](../IAM.md#file-storage--api-gateway--oci-functions)

```sh
python scripts/validate_scenarios.py --case file-storage --case functions --case api-gateway --case application-services --output /tmp/oci-lenz-app-services
python scripts/validate_scenarios.py --ai --case application-services --output /tmp/oci-lenz-app-services-ai
```

```sh
oci-lenz sample --scenario application-services --output /tmp/oci-lenz-app-snapshot
oci-lenz draw --snapshot /tmp/oci-lenz-app-snapshot/snapshot.json --output /tmp/oci-lenz-app-diagram
```

<a name="lb와-nlb의-백엔드-연결"></a>
## LB and NLB backend connections

Registered backend IPs resolve to a unique observed VNIC or supported endpoint in the same VCN. A matching NLB `target_id` can establish a stronger exact identity. Duplicate or out-of-scope addresses stay unresolved. An unmatched registration appears inside its Backend Set, and `--redact` hides the address. Regenerate when its label footprint invalidates a saved layout.

A registration that already provides an IP skips unnecessary detail reads. An OCID registration without an IP can use scoped read-only lookups. Results are recorded in `target_resolution_status` and `target_resolution_stage`. Original registration ID/IP/port and evidence remain. Raw responses, credentials, instance metadata and userdata are excluded.

```sh
python scripts/validate_scenarios.py --ai --case nlb-backends --output /tmp/oci-lenz-nlb-backends
```

<a name="화살표-가독성과-공간-사용"></a>
## Arrow readability and spacing

Connector contract v2 recommends 72px between connected items and fanout rows and 96px for network paths. Shared branches can use row or side buses. Independent arrows need separate heads and clear normal approaches. The score checks `connector_clearance_shortfall`, `fanout_row_obstructions`, `crowded_arrowheads` and `short_arrow_shafts`. Replay keeps geometry while using current routing and quality checks. Generate a fresh layout to add space. Existing snapshots suffice.

Quality v6 reports `unused_boundary_area_ratio` and `design_feedback.unused_boundary_space`. Its `bounds` and `trim` guide reductions that preserve children and existing paths. Review rejects candidate layouts that make connector clearance or approaches worse. Every page has an editable verification footer outside the frames, with distinct text for AI-assisted and diagnostic/manual layouts.

<a name="oke-네트워크-표시"></a>
## OKE network views

Read the selected cluster and node-pool network fields through List/Get operations. Use official icon 74 to show the cluster's OKE API endpoint and observed IP in its endpoint subnet. If the subnet is unresolved, use the known VCN or compartment. The diagram models the API endpoint, with no claim about physical control-plane placement. Persist only IPv4/IPv6 addresses from endpoint URLs.

Existing Compute workers stay unique and node pools provide evidence without frames or arrows. A VCN-native CNI Pod subnet gets an `OKE Pod Subnet` line in its header when its exact subnet ID and VCN match the collected inventory. The header keeps its name and CIDR. Flannel, unresolved subnets, virtual nodes, pods, Services and Ingress are outside this depiction. Backend and route links follow their own API evidence. Recollect to add the OKE metadata. Test with `oci-lenz sample --scenario oke --output /tmp/oci-lenz-oke`.

<a name="조회-범위-밖-remote-peering-리전-표시"></a>
## Remote Peering references outside collection scope

A valid distinct `peer_region_name` in a local RPC can place an unresolved peer in an external region frame. Group references to the same region while retaining separate endpoints. The official icon and dotted line show the local API reference, with no additional OCI calls or inferred remote VCN/DRG. Invalid, conflicting, missing or local region values keep the generic unresolved reference when appropriate. Existing observed peers are reused. A new external frame changes the layout signature, so generate a fresh layout before replaying it. Use `remote-regions` to test this behavior.

- [RemotePeeringConnection](https://docs.oracle.com/en-us/iaas/tools/python/latest/api/core/models/oci.core.models.RemotePeeringConnection.html)

<a name="lpg-아이콘과-연결선-접점"></a>
## LPG icons and connector attachment

Use the circular routing art from Oracle's Local VCN Peering diagram, mapped to library entry 30. Preserve LPG identity, VCN parent and API relationships with the observed name as a native label. Replace old tag layouts with new geometry. Side-center endpoint alignment can absorb height differences of up to 8px, while retaining separate branches and obstacle avoidance. Larger offsets use orthogonal routes. Review real coordinates or SVG when assessing perceived diagonals. One native center label `Local Peering` is displayed per LPG pair even when API references are bidirectional.

<a name="vcn-경계의-게이트웨이-표시"></a>
## Gateways on the VCN boundary

Center IGW, NAT Gateway and Service Gateway icons on their evidenced VCN's right boundary near the bottom. Keep the names beneath the symbols. Native `vcn_id`, parent, relationships and scope remain intact. Only those gateway kinds with an observed VCN may straddle the boundary. Ordinary bounds checks still apply to subnets and Compute. Outer halves must stay inside the compartment, with clear neighboring resources and headings. Regenerate older geometry that placed these gateways entirely inside the VCN.

<a name="여러-리전과-컴파트먼트를-함께-수집"></a>
## Collect multiple regions and compartments

The example reads four explicit combinations. It uses one profile and tenancy, with scoped pagination, retries and coverage. Coverage distinguishes successful empty listings from failed or denied API calls by region, compartment and API.

The result is one `snapshot.json` and one tenancy-and-date Draw.io/PNG pair. Each observed region has its own frame. Compartments may appear in multiple regions while keeping the same global identity. Identical global Edge WAF observations use one resource with both `observed_regions`, outside the regional frames. Other cross-region ID collisions are rejected.

Collected RPC peers link by exact `peer_id`. An unresolved peer with a known selected region appears as a reference there. A peer beyond scope uses an external region frame. No extra regions, VCNs, DRGs or IP-only cross-region matches are inferred. Explicit service groups split into regional panels. Single-region snapshots still use `scope.region`. Multi-region snapshots use `scope.regions` and per-resource `region`. Generate new geometry for multi-region input. `--no-ai` runs a diagnostic layout.

```sh
oci-lenz collect --profile READONLY \
  --region ap-seoul-1 --region ap-tokyo-1 \
  --compartment-id COMPARTMENT_A_OCID --compartment-id COMPARTMENT_B_OCID \
  --output /local/private-multi-region/inventory
oci-lenz draw --snapshot /local/private-multi-region/inventory/snapshot.json \
  --output /local/private-multi-region/diagrams
```

```sh
oci-lenz sample --scenario multi-region --output /local/synthetic-multi/inventory
oci-lenz draw --snapshot /local/synthetic-multi/inventory/snapshot.json \
  --output /local/synthetic-multi/diagrams
```
