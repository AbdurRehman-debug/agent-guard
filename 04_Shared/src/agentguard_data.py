"""Small, non-destructive helpers for reading the supplied AgentGuard JSON files."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


def extract_records(value: Any) -> list[dict]:
    """Return records from common JSON list/container forms."""
    if isinstance(value, list):
        return value
    if isinstance(value, dict):
        for key in ("data", "trajectories", "examples", "records"):
            records = value.get(key)
            if isinstance(records, list):
                return records
        if "trajectory" in value:
            return [value]
    raise ValueError("Unsupported JSON structure")


def load_records(path: str | Path) -> list[dict]:
    """Load trajectory records without altering the source file."""
    path = Path(path)
    with path.open("r", encoding="utf-8") as handle:
        return extract_records(json.load(handle))


def sha256_file(path: str | Path) -> str:
    """Calculate a file digest in bounded-size chunks."""
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()
