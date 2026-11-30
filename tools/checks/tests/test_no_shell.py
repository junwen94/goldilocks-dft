"""Tests of tools/checks/no_shell.py, run on small trees in a temporary folder."""

import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "no_shell.py"
REPO = Path(__file__).resolve().parents[3]


def run(root: Path) -> subprocess.CompletedProcess[str]:
    """Run the script; it writes nothing to stderr, so anything there is a crash."""
    result = subprocess.run([sys.executable, str(SCRIPT), str(root)], capture_output=True, text=True, check=False)
    assert result.stderr == "", result.stderr
    return result


@pytest.mark.parametrize(
    ("place", "code", "fails"),
    [
        ("src/goldilocks_dft", "import subprocess\n", True),
        ("src/goldilocks_dft", "from multiprocessing import get_context\n", True),
        ("src/goldilocks_dft", "from concurrent.futures import ProcessPoolExecutor\n", True),
        ("src/goldilocks_dft", "import os\nos.system('ls')\n", True),
        ("src/goldilocks_dft", "import os\nos.execvp('x', ['x'])\n", True),
        ("src/goldilocks_dft", "from os import posix_spawn\n", True),
        ("src/goldilocks_dft", "import asyncio\nasyncio.create_subprocess_exec('x')\n", True),
        ("tests/unit", "import subprocess\nsubprocess.run(['x'], shell=True)\n", True),
        ("tools/checks", "def f(run, flag):\n    run('x', shell=flag)\n", True),
        ("src/goldilocks_dft", "from concurrent.futures import ThreadPoolExecutor\n", False),
        ("src/goldilocks_dft", "import os\nos.environ.get('HOME')\n", False),
        ("tests/unit", "import subprocess\nsubprocess.run(['x'], shell=False)\n", False),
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
