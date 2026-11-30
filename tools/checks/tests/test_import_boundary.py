"""Tests of tools/checks/import_boundary.py, run on small trees in a temporary folder."""

import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "import_boundary.py"
REPO = Path(__file__).resolve().parents[3]


def run(root: Path) -> subprocess.CompletedProcess[str]:
    """Run the script; it writes nothing to stderr, so anything there is a crash."""
    result = subprocess.run([sys.executable, str(SCRIPT), str(root)], capture_output=True, text=True, check=False)
    assert result.stderr == "", result.stderr
    return result


@pytest.mark.parametrize(
    ("place", "code", "fails"),
    [
        ("src/goldilocks_dft", "import aiida.orm\n", True),
        ("tests/unit", "from aiida_quantumespresso.calculations import pw\n", True),
        ("tools/checks", "import goldilocks_ml.inference\n", True),
        ("src/goldilocks_dft", "from goldilocks_core import advisors\n", True),
        ("tests/unit", "import importlib\nimportlib.import_module('aiida')\n", True),
        ("tests/unit", "from importlib import import_module as im\nim(name='goldilocks_core')\n", True),
        ("src/goldilocks_dft", "import importlib\nname = 'json'\nimportlib.import_module(name)\n", True),
        ("src/goldilocks_dft", "x = __import__('json')\n", True),
        ("tests/unit", "import importlib\nimportlib.import_module('json')\n", False),
        ("tools/reference/golden", "import goldilocks_ml\n", False),
        (".venv/lib", "import aiida\n", False),
        ("src/goldilocks_dft", "import json\nfrom . import cli\n", False),
    ],
)
def test_planted_code(tmp_path: Path, place: str, code: str, fails: bool) -> None:
    (tmp_path / place).mkdir(parents=True)
    (tmp_path / place / "planted.py").write_text(code)
    result = run(tmp_path)
    assert result.returncode == int(fails), result.stdout
    if fails:
        assert f"{place}/planted.py:" in result.stdout


def test_this_repository_passes() -> None:
    result = run(REPO)
    assert result.returncode == 0, result.stdout
