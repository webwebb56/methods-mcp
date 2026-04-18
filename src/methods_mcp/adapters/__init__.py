"""Adapter registry.

Each adapter is a subdirectory with four files per the community-registry
contract: `manifest.yaml`, `adapter.py`, `Dockerfile`, `README.md`. On server
start we scan this package, load each `manifest.yaml`, and register the
corresponding tool.

For v0.1 only `limma` is scaffolded. Loading is explicit (import, don't scan)
to keep the startup path dead-simple while the pattern matures.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


HERE = Path(__file__).parent


@dataclass(frozen=True)
class AdapterSpec:
    """Loaded `manifest.yaml` for one adapter."""
    name: str
    version: str
    container: str
    inputs: dict[str, Any]
    outputs: dict[str, Any]
    manifest_path: Path

    @property
    def container_url_env(self) -> str:
        # e.g. "limma" → "MD_LAB_METHOD_LIMMA_URL"
        return f"MD_LAB_METHOD_{self.name.upper()}_URL"


def load_adapter(name: str) -> AdapterSpec:
    path = HERE / name / "manifest.yaml"
    if not path.exists():
        raise FileNotFoundError(f"adapter manifest missing: {path}")
    data = yaml.safe_load(path.read_text())
    return AdapterSpec(
        name=data["name"],
        version=data["version"],
        container=data["container"],
        inputs=data.get("inputs", {}),
        outputs=data.get("outputs", {}),
        manifest_path=path,
    )


# Explicit registry for v0.1. Grows as adapters land.
ADAPTERS: dict[str, AdapterSpec] = {
    "limma": load_adapter("limma"),
}
