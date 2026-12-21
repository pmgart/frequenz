"""Station data bundled with a packaged Beta (``frequenzradio/data/beta``).

A packaged install has no private workstation state, so the app reads the verified directory,
the Checked tier, the editorial review decisions and the playback-check results from read-only
files inside the package. Environment variables set by a local launcher still win, and the
private workstation files win over the bundled copies when they exist.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import MutableMapping

from .paths import data_dir, package_dir


def beta_data_dir() -> Path:
    return package_dir() / "data" / "beta"


def bundled(name: str) -> Path | None:
    path = beta_data_dir() / name
    return path if path.is_file() else None


def prefer_private(private: Path, name: str) -> Path:
    """The private workstation file when present, else the bundled copy (which may be missing)."""
    if private.is_file():
        return private
    return beta_data_dir() / name


def apply_bundled_defaults(environ: MutableMapping[str, str] = os.environ) -> bool:
    """Point the catalog at the bundled data unless a launcher already chose a directory."""
    verified = bundled("verified.json")
    if verified is None or environ.get("FREQUENZ_LOCAL_DIRECTORY"):
        return False
    environ["FREQUENZ_LOCAL_DIRECTORY"] = str(verified)
    # The verified index is a per-user cache built from the bundled directory on first start;
    # favorites and history live in it, never in the package.
    environ.setdefault("FREQUENZ_CATALOG", str(data_dir() / "local-station-index.sqlite"))
    tier = bundled("checked-tier.sqlite")
    if tier is not None:
        environ.setdefault("FREQUENZ_CHECKED", str(tier))
    return True
