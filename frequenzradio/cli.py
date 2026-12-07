"""Frequenz CLI: play, browse the local directory, or stage a catalog review."""

from __future__ import annotations

import argparse
import logging
import sqlite3
import sys
from pathlib import Path

from . import __version__


def _bounded_int(minimum: int, maximum: int):
    def parse(value: str) -> int:
        try:
            number = int(value)
        except ValueError:
            raise argparse.ArgumentTypeError(f"not an integer: {value!r}") from None
        if not minimum <= number <= maximum:
            raise argparse.ArgumentTypeError(
                f"must be between {minimum} and {maximum}"
            )
        return number
    return parse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="frequenz",
        description="FREQUENZ: a native, local and ad-free radio globe for Fedora, Ubuntu and macOS.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("-v", "--verbose", action="store_true", help="debug logging")
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("sync", help="install the bundled station directory locally (offline)")
    review = sub.add_parser("catalog-review", help="check streams and write an approval report (never imports)")
    destination = review.add_mutually_exclusive_group(required=True)
    destination.add_argument("--output", type=Path, help="new JSON report path")
    destination.add_argument("--report-dir", type=Path, help="append a dated report and reuse its prior health history")
    review.add_argument("--candidates", type=Path, help="optional candidate snapshot to compare")
    review.add_argument("--previous", type=Path, help="previous review for stream health history")
    review.add_argument("--discover", action="store_true", help="look for unlisted public Sveriges Radio links")
    sub.add_parser("stats", help="show catalog statistics")

    search = sub.add_parser("search", help="search stations in the local catalog")
    search.add_argument("query")
    search.add_argument("--limit", type=_bounded_int(1, 1000), default=20)

    sub.add_parser("doctor", help="check GTK, GStreamer and OpenGL prerequisites")
    build_globe_parser = sub.add_parser(
        "build-globe", help="download Natural Earth data and build the globe's vector map (needs shapely)"
    )
    build_globe_parser.add_argument("--workers", type=_bounded_int(1, 8), default=None,
                                    help="parallel processes (default: up to 4)")
    sub.add_parser("gui", help="start the desktop app (default)")
    return parser


def _cmd_build_globe(args: argparse.Namespace) -> int:
    from .paths import globe_dir, naturalearth_dir

    try:
        from .globe_build import build_globe, fetch_sources
    except ImportError as exc:
        print(
            f"building the globe needs shapely ({exc}).\n"
            "  pip install 'frequenzradio[build]'\n"
            "  or the distribution package: sudo dnf install python3-shapely "
            "/ sudo apt install python3-shapely",
            file=sys.stderr,
        )
        return 1

    def log(message: str) -> None:
        print(message, file=sys.stderr, flush=True)

    fetch_sources(naturalearth_dir(), log=log)
    log(f"building the vector map into {globe_dir()}")
    manifest = build_globe(naturalearth_dir(), globe_dir(), workers=args.workers, log=log)
    log(f"done in {manifest['seconds']}s: {len(manifest['layers'])} layers")
    return 0


def _cmd_sync() -> int:
    from .directory import open_directory_catalog

    catalog = open_directory_catalog()
    try:
        print(f"Loaded {catalog.stats().stations} stations from the bundled directory (offline).")
    finally:
        catalog.close()
    return 0


def _cmd_review(args: argparse.Namespace) -> int:
    from .directory import bundled_snapshot, load_snapshot
    from .directory_review import load_previous, report_paths, run_review

    output, prior = report_paths(args.report_dir) if args.report_dir is not None else (args.output, None)
    previous = args.previous or prior
    result = run_review(bundled_snapshot(), output,
                        candidates=load_snapshot(args.candidates) if args.candidates else None,
                        previous=load_previous(previous) if previous else None,
                        discover=args.discover)
    verified = sum(row["decodes_audio"] for row in result["health"])
    print(f"{verified}/{len(result['health'])} catalog streams decoded; "
          f"{len(result['proposals'])} candidate changes; {len(result['research'])} research leads.")
    if result.get("research_warning"):
        print(result["research_warning"], file=sys.stderr)
    print(f"Review only; catalog unchanged: {output}")
    return 0


def _cmd_stats() -> int:
    from .directory import DIRECTORY_DIGEST, open_directory_catalog

    catalog = open_directory_catalog()
    stats = catalog.stats()
    print(f"catalog:        {catalog.path}")
    print(f"places:         {stats.places}")
    print(f"stations:       {stats.stations}")
    print(f"searchable:     {stats.search_rows} (in the search index)")
    print(f"favorites:      {stats.favorites}")
    print(f"snapshot:       {catalog.get_meta(DIRECTORY_DIGEST)}")
    catalog.close()
    return 0


def _cmd_search(args: argparse.Namespace) -> int:
    from .directory import open_directory_catalog

    catalog = open_directory_catalog()
    rows = catalog.search(args.query, args.limit)
    for row in rows:
        place = row["place_title"] or ""
        country = row["country"] or ""
        print(f"{row['id']:<10} {row['title']:<40} {place} ({country})")
    if not rows:
        print("no matches")
    catalog.close()
    return 0


def _cmd_doctor() -> int:
    from .doctor import run_doctor

    return run_doctor()


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.WARNING,
        format="%(levelname)s %(name)s: %(message)s",
    )
    try:
        if args.command == "sync":
            return _cmd_sync()
        if args.command == "catalog-review":
            return _cmd_review(args)
        if args.command == "stats":
            return _cmd_stats()
        if args.command == "search":
            return _cmd_search(args)
        if args.command == "doctor":
            return _cmd_doctor()
        if args.command == "build-globe":
            return _cmd_build_globe(args)
    except (sqlite3.Error, OSError, ValueError) as exc:
        if args.verbose:
            logging.exception("command failed")
        print(f"frequenz: {exc}", file=sys.stderr)
        return 1

    from .fonts import register_bundled_fonts
    from .app import run_gui

    register_bundled_fonts()
    return run_gui(["frequenz"])
