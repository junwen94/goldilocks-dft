"""The goldilocks-dft command. PR 2 gives it --version; E3 adds serve, capabilities and inspect (plan)."""

import argparse
from collections.abc import Sequence

from goldilocks_dft import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="goldilocks-dft",
        description="Recommends DFT parameters and writes calculation inputs.",
    )
    parser.add_argument("--version", action="version", version=f"goldilocks-dft {__version__}")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    parser.parse_args(argv)
    parser.print_help()
    return 0
