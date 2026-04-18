"""limma adapter — dispatches to the method-limma container.

Container (separate repo, not yet built): a small FastAPI app that accepts
`POST /run` with the input payload and returns the output payload verbatim.
Inside the container: rpy2 → limma::lmFit / eBayes.
"""
from __future__ import annotations

import os
from typing import Any

import httpx

from methods_mcp.adapters import ADAPTERS


async def run(payload: dict[str, Any]) -> dict[str, Any]:
    """Dispatch `limma(payload)` to the method-limma container.

    Returns the container's JSON body on success. On container-unavailable,
    returns a structured stub so the caller can distinguish "method failed"
    from "method not yet deployed."
    """
    spec = ADAPTERS["limma"]
    url = os.environ.get(spec.container_url_env, "http://localhost:7201")
    try:
        async with httpx.AsyncClient(timeout=300) as client:
            r = await client.post(f"{url}/run", json=payload)
            r.raise_for_status()
            return r.json()
    except httpx.RequestError as e:
        return {
            "status": "container_unavailable",
            "adapter": spec.name,
            "adapter_version": spec.version,
            "container_image": spec.container,
            "container_url": url,
            "error": f"{type(e).__name__}: {e}",
            "hint": (
                "The method-limma container isn't running. Expected at "
                f"{url} (override with {spec.container_url_env}). "
                "This adapter is W2 skeleton; container ships in W2–W3."
            ),
        }
