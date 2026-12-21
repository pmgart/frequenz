"""Entry point of the packaged ``frequenz-beta`` command.

It points the app at the station data bundled in the package, then runs the normal CLI.
``python -m frequenzradio`` and the private workstation launcher do not go through here.
"""

from __future__ import annotations

from .bundle import apply_bundled_defaults
from .cli import main as cli_main


def main(argv: list[str] | None = None) -> int:
    apply_bundled_defaults()
    return cli_main(argv)
