"""methods-mcp FastMCP server.

Exposes one tool per registered adapter. v0.1 ships limma only.
"""
from __future__ import annotations

from typing import Any

from fastmcp import FastMCP
from pydantic import BaseModel, Field

from methods_mcp import __version__
from methods_mcp.adapters import ADAPTERS
from methods_mcp.adapters.limma import adapter as limma_adapter

mcp: FastMCP = FastMCP("methods-mcp", version=__version__)


class LimmaInput(BaseModel):
    intensity_parquet: str = Field(..., description="Local path or S3 URI to long-format intensity parquet.")
    metadata_parquet: str = Field(..., description="Local path or S3 URI to sample metadata parquet.")
    contrast: dict[str, Any] = Field(..., description="Contrast spec, e.g. {'case': 'keto', 'control': 'control'}.")
    params: dict[str, Any] = Field(default_factory=dict, description="Method params; merged over adapter defaults.")


@mcp.tool()
async def limma(args: LimmaInput) -> dict[str, Any]:
    """Differential expression via limma eBayes.

    Runs limma::lmFit + limma::eBayes with trend=TRUE and robust=TRUE by
    default (suited to label-free proteomics log-intensities). Dispatches
    to the method-limma container.

    Returns per-feature results (parquet path) plus a summary object, a
    free-text methods sentence, and a ProvenanceRecord the caller appends
    to .md-lab/provenance.jsonl.

    On container unavailable, returns {"status": "container_unavailable", …}.
    """
    return await limma_adapter.run(args.model_dump())


@mcp.tool()
def list_adapters() -> list[dict[str, Any]]:
    """List installed method adapters and their container images.

    Callable without a container running. Useful for discovery.
    """
    return [
        {
            "name": spec.name,
            "version": spec.version,
            "container": spec.container,
            "inputs": list(spec.inputs.keys()),
            "outputs": list(spec.outputs.keys()),
        }
        for spec in ADAPTERS.values()
    ]
