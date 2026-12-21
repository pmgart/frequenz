"""Bundled controls have complete, pinned icon provenance and license notices."""

import hashlib
import json
import re
from pathlib import Path
from xml.etree import ElementTree

from frequenzradio.paths import asset, package_dir


ICONS = asset("icons/symbolic")
SHAPES = {"svg", "g", "path", "circle", "rect", "line", "polyline", "polygon", "ellipse"}
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
SHA256 = re.compile(r"[0-9a-f]{64}")


def manifest(family):
    return json.loads((ICONS / f"{family}-source.json").read_text(encoding="utf-8"))


def shipped_sha256(name, view_box):
    data = (ICONS / name).read_bytes()
    svg = ElementTree.fromstring(data)
    assert svg.attrib["viewBox"] == view_box, name
    assert all(el.tag.rsplit("}", 1)[-1] in SHAPES for el in svg.iter()), name
    return hashlib.sha256(data).hexdigest()


def test_settings_uses_the_selected_phosphor_gear_light():
    source = manifest("phosphor")
    assert source["commit"] == "2b75f3ad12b420c9504ef05df8d2564a28f8500e"
    assert source["files"]["fq-settings-symbolic.svg"] == {
        "upstream_path": "assets/light/gear-light.svg",
        "sha256": "f31ef3e36fb8ffdbdffba0cff464412fe3f903c606e06438129f7a7937b366e8",
    }


def test_owned_control_icons_have_unique_pinned_provenance_and_licenses():
    covered = set()
    for family, repository, copyright, view_box in (
        ("iconoir", "iconoir-icons/iconoir", b"Copyright (c) 2021 Luca Burgio", "0 0 24 24"),
        ("phosphor", "phosphor-icons/core", b"Copyright (c) 2023 Phosphor Icons", "0 0 256 256"),
    ):
        provenance = manifest(family)
        assert provenance["repository"] == f"https://github.com/{repository}"
        assert re.fullmatch(r"[0-9a-f]{40}", provenance["commit"])
        license_bytes = (ICONS / f"LICENSE-{family}.txt").read_bytes()
        assert hashlib.sha256(license_bytes).hexdigest() == provenance["license_sha256"]
        assert b"MIT License" in license_bytes and copyright in license_bytes
        for name, metadata in provenance["files"].items():
            assert name not in covered
            covered.add(name)
            assert shipped_sha256(name, view_box) == metadata["sha256"], name
            if "redrawn" in metadata:
                # Drawn again for FREQUENZ (same motif, new geometry); the adapted upstream file it replaced stays on record.
                assert set(metadata) == {"sha256", "upstream_path", "redrawn", "replaces_sha256", "redraw"}, name
                assert DATE.fullmatch(metadata["redrawn"]) and metadata["redraw"].strip(), name
                assert SHA256.fullmatch(metadata["replaces_sha256"]) and metadata["replaces_sha256"] != metadata["sha256"], name
            else:
                assert set(metadata) == {"sha256", "upstream_path"}, name
    own = manifest("frequenz")
    assert own["project"] == "FREQUENZ" and own["license"] == "GPL-3.0-or-later" and own["license_file"] == "LICENSE"
    # The licence sits at the source root (the installed site-packages tree has no LICENSE beside the package).
    assert b"GNU GENERAL PUBLIC LICENSE" in (Path(__file__).resolve().parents[1] / own["license_file"]).read_bytes()
    for name, metadata in own["files"].items():
        assert name not in covered
        covered.add(name)
        assert shipped_sha256(name, "0 0 24 24") == metadata["sha256"], name
        assert set(metadata) == {"sha256", "drawn", "description"}, name
        assert DATE.fullmatch(metadata["drawn"]) and metadata["description"].strip(), name
    assert covered == {path.name for path in ICONS.glob("*.svg")}
    referenced = {match for path in package_dir().glob("*.py") for match in
                  re.findall(r"\bfq-[a-z0-9-]+-symbolic\.svg\b|\bfq-[a-z0-9-]+-symbolic\b", path.read_text())}
    assert {name.removesuffix(".svg") + ".svg" for name in referenced} <= covered
    assert not (ICONS / "LICENSE-lucide.txt").exists()


def test_redrawn_controls_and_the_own_glass_icon_are_on_record():
    # 0.5.4: the five controls redrawn on 2026-12-16 are recorded in iconoir-source.json, the glass icon drawn for
    # FREQUENZ in frequenz-source.json (until 0.5.3 these tests carried their hashes instead).
    redrawn = {name for name, metadata in manifest("iconoir")["files"].items() if "redrawn" in metadata}
    assert redrawn == {"fq-globe-symbolic.svg", "fq-heart-filled-symbolic.svg", "fq-heart-symbolic.svg",
                       "fq-radio-symbolic.svg", "fq-sun-symbolic.svg"}
    assert set(manifest("frequenz")["files"]) == {"fq-glass-symbolic.svg"}