# OCI-Lenz requirements

**English** · [한국어](../PRD.md)

## Product scope

OCI-Lenz reads a selected OCI inventory and generates an editable Draw.io architecture page, a corresponding PNG and an editable information index. The CLI supports explicitly selected regions and compartments, with read-only SDK operations and no automatic discovery outside scope. Separate `collect` and `draw` so an existing snapshot can be rendered without another OCI call.

## Inventory and evidence

Cover VCNs, subnets, Compute and VNICs, network gateways, NSGs, route tables, LB/NLB and their configured backends, DRG and its attachments, local and remote peering, IPSec VPN and FastConnect. Also cover Regional WAF, Edge WAF, Base DB, MySQL, Autonomous DB, ExaCC, ExaCI, Exascale, Oracle GoldenGate, OCI Cache, PostgreSQL, OpenSearch, NoSQL, Object Storage, Container Registry, DevOps, File Storage, API Gateway, OCI Functions and OKE network metadata. API relationships drive diagram connections. Unverified targets stay unresolved.

Regional WAF points to its observed protected LB. Edge WAF uses configured origins and uniquely observed public targets. Omit `DELETED` Edge WAF policies and report exclusions in coverage. Represent DRG attachment facts as evidenced direct links. VPN containers use observed tunnel ownership. FastConnect retains actual circuit and physical mappings. Model OKE endpoints and evidenced Pod Subnets. Do not infer container workloads, gateway traffic, routing-policy behavior or physical control planes.

Use read-only control-plane data. Scope exclusions include secrets and private keys, database catalogs and contents, Data Guard, VPN device settings, object/image/source contents, execution variables, network scans, DNS guesses and claims of live reachability.

## Presentation and quality

Use the official editable OCI icons and native labels and connectors. Show actual names and representative observed IPs locally, with complete detail in the information index. Multi-region output uses one frame per region, while a compartment can appear under several frames. Explicit groups may span VCNs and split by region. Use observed subnet and VCN boundaries. Hostnames and unresolved IDs remain explicit references.

AI controls geometry from aliases and measured label footprints. Validate native ownership, API evidence, clipping, overlap, spacing, orthogonal routes, and connector approaches. Keep internal LB/backend direction and normal target approaches. Clear crossings can use line jumps. Revisions can trim unused boundary space while protecting existing connector paths. Report unresolved quality as `needs_review`. Saved geometry must match the current overview scene signature. Diagnostic mode runs without AI.

## Privacy and outputs

Apply real data locally. Send aliases and user-approved reference images to the model. Send masked previews for visual review. Keep real snapshots, images and XML outside Git. Public examples use independently synthetic fixtures. `--redact` masks display data and replaces the tenancy in the output filename. The main Draw.io and PNG share `<tenancy>_architecture_<YYYYMMDD>` based on the local generation date. Coverage distinguishes successful zero-resource calls from failed and unsupported calls.

## Validation

Validate installation and the standard CLI with synthetic fixtures independently of OCI access. Compare live scope and relationship evidence only when an authorized profile is available. Confirm native editability, replay and PNG export separately from visual design and real traffic verification.
