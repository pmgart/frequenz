"""Bundled controls have complete, pinned icon provenance and MIT notices."""

import hashlib
import json
import re
from xml.etree import ElementTree

from frequenzradio.paths import asset, package_dir


ICONS = asset("icons/symbolic")


def manifest(family):
    return json.loads((ICONS / f"{family}-source.json").read_text(encoding="utf-8"))


def test_settings_uses_the_selected_phosphor_gear_light():
    source = manifest("phosphor")
    assert source["commit"] == "2b75f3ad12b420c9504ef05df8d2564a28f8500e"
    assert source["files"] == {
        "fq-settings-symbolic.svg": {
            "upstream_path": "assets/light/gear-light.svg",
            "sha256": "f31ef3e36fb8ffdbdffba0cff464412fe3f903c606e06438129f7a7937b366e8",
        },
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
            data = (ICONS / name).read_bytes()
            assert hashlib.sha256(data).hexdigest() == metadata["sha256"]
            svg = ElementTree.fromstring(data)
            assert svg.attrib["viewBox"] == view_box
            assert all(el.tag.rsplit("}", 1)[-1] in {"svg", "g", "path", "circle", "rect", "line", "polyline", "polygon", "ellipse"}
                       for el in svg.iter())
    assert covered == {path.name for path in ICONS.glob("*.svg")}
    referenced = {match for path in package_dir().glob("*.py") for match in
                  re.findall(r"\bfq-[a-z0-9-]+-symbolic\.svg\b|\bfq-[a-z0-9-]+-symbolic\b", path.read_text())}
    assert {name.removesuffix(".svg") + ".svg" for name in referenced} <= covered
    assert not (ICONS / "LICENSE-lucide.txt").exists()
