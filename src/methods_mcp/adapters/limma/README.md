# limma adapter

Differential expression via [limma](https://bioconductor.org/packages/release/bioc/html/limma.html) (`lmFit` + `eBayes`, with `trend=TRUE` and `robust=TRUE` on by default for label-free proteomics).

## Files

| File | Role |
|---|---|
| [manifest.yaml](./manifest.yaml) | Adapter identity + input/output schema |
| [adapter.py](./adapter.py) | Python dispatcher — posts to the container over HTTP |
| Dockerfile | Container definition (not yet built) |

## Container contract

The companion container (`ghcr.io/webwebb56/method-limma:0.1.0`) listens on port 7201 and exposes:

- `GET /health` → `{"status": "ok", "r_version": ..., "limma_version": ...}`
- `POST /run` → runs limma on the posted payload, returns results

The payload shape matches `manifest.yaml#inputs`. The response matches `manifest.yaml#outputs` plus a `provenance` record per Appendix C of the handoff spec.

## Defaults

- `trend: true`, `robust: true`, `adjust_method: BH`
- `min_samples_per_group: 3` — refuse to run below this with a clear warning
- Log2-transformed intensities expected; adapter does NOT re-transform

## Status

**W2 skeleton.** Container not built. `adapter.py` returns `status: "container_unavailable"` when the container isn't reachable.
