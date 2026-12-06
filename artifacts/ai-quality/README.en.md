# AI-generated synthetic architecture examples

**English** · [한국어](README.md)

These independent fixtures come from `oci_lenz.model.sample` and `oci_lenz.synthetic`. Names, addresses, and relationships are synthetic. The examples used a local Codex model, the pinned Draw.io skill, editable Oracle icons and `assets/reference/layout-guide.png`. Each PNG was exported from the adjacent `architecture.drawio` file.

| Case | Topology | PNG | Editable source |
| --- | --- | --- | --- |
| basic | 1 VCN, 1 Compute instance and 1 Backend Set | [PNG](basic/architecture.png) | [Draw.io](basic/architecture.drawio) |
| overview | 2 compartments and 3 VCNs | [PNG](overview/architecture.png) | [Draw.io](overview/architecture.drawio) |
| fanout | 3 Backend Sets and 8 Compute instances | [PNG](fanout/architecture.png) | [Draw.io](fanout/architecture.drawio) |
| dense | 24 Compute instances and 4 empty subnets | [PNG](dense/architecture.png) | [Draw.io](dense/architecture.drawio) |

Each case includes the snapshot, coverage, saved layout, visual review, validation and an information-index PNG. [Matrix report](matrix-report.json)

<a name="재현"></a>
## Reproduction

Run the commands from a clone with an active virtual environment and Draw.io Desktop. The runner rechecks saved artifacts on resume when hashes, geometry and input agree.

```sh
python scripts/validate_scenarios.py --ai --resume \
  --case basic --case overview --case fanout --case dense --output artifacts/ai-quality
```

Replay a saved layout into a separate output directory without calling the model.

```sh
oci-lenz draw --snapshot artifacts/ai-quality/fanout/snapshot.json \
  --reuse-layout artifacts/ai-quality/fanout/skill-layout.json \
  --output /tmp/oci-lenz-fanout-replay
```

Generate new AI layouts in a directory outside the repository. Use `--reuse-layout` to reproduce saved geometry.

```sh
python scripts/validate_scenarios.py --ai --case basic --case overview \
  --case fanout --case dense --output /tmp/oci-lenz-new-ai-quality
```

<a name="검수-범위와-한계"></a>
## Validation scope and limits

The recorded 2026-11-17 inspection checks resource evidence, editable labels and vectors, clipping, overlap, XML replay, PNG chunks, CRCs and text metadata. Visual inspection checked for missing icons and cut-off labels. Flow reports cover orthogonal connectors, native port alignment and resource/title collisions. The editability check saved changes to a fanout copy and retained 364 cell IDs. [Inspection](inspection.json) · [Editability verification](editability-verification.json)

`accepted` describes the assessment of that masked preview. The examples cover synthetic single-region topologies without DB, OKE, DRG or Peering collection. Review excess space, long paths and dense crossings for each new design. The screenshots do not establish network reachability.
