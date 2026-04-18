"""Skeleton smoke tests for methods-mcp."""
from __future__ import annotations

import pytest

from methods_mcp.adapters import ADAPTERS, load_adapter
from methods_mcp.server import mcp


def test_limma_adapter_loaded():
    spec = ADAPTERS["limma"]
    assert spec.name == "limma"
    assert spec.version == "0.1.0"
    assert spec.container.startswith("ghcr.io/webwebb56/method-limma:")
    assert "intensity_parquet" in spec.inputs
    assert "results_parquet" in spec.outputs


def test_adapter_manifest_round_trip_is_stable():
    spec = load_adapter("limma")
    assert spec.name == "limma"
    assert spec.inputs["intensity_parquet"]["required"] is True


async def test_list_adapters_tool():
    tools = await mcp.list_tools()
    tool_names = {t.name for t in tools}
    assert "limma" in tool_names
    assert "list_adapters" in tool_names


async def test_limma_adapter_returns_container_unavailable_stub():
    """With no container running, adapter.run() should return a structured stub."""
    from methods_mcp.adapters.limma import adapter as limma_adapter
    result = await limma_adapter.run({
        "intensity_parquet": "/tmp/fake.parquet",
        "metadata_parquet": "/tmp/fake_meta.parquet",
        "contrast": {"case": "a", "control": "b"},
        "params": {},
    })
    assert result["status"] == "container_unavailable"
    assert result["adapter"] == "limma"
    assert "hint" in result
