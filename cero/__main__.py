"""Executable entry point for the CERO player."""

from __future__ import annotations

import argparse
import logging
import os
import sys

from gi.repository import GLib

from . import __app_id__, __app_name__, __version__
from .ui.app import CeroApp


def main() -> int:
    parser = argparse.ArgumentParser(prog="cero", description=f"{__app_name__}: Music Assistant player")
    parser.add_argument("-V", "--version", action="version", version=f"{__app_name__} {__version__}")
    parser.parse_args()
    log_level = logging.DEBUG if os.environ.get("CERO_DEBUG") else logging.INFO
    logging.basicConfig(
        level=log_level,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
    # Without this, X11 reports WM_CLASS "python" and the window is not matched to the launcher
    GLib.set_prgname(__app_id__)
    GLib.set_application_name(__app_name__)
    app = CeroApp()
    return app.run(sys.argv[:1])


if __name__ == "__main__":
    raise SystemExit(main())
