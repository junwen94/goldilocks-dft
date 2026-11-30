"""The module contract in pyproject.toml (plan, owner's decision 10), run on a copy of the package with a violation
planted in it."""

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[3]
LINT_IMPORTS = Path(sys.executable).parent / "lint-imports"

# Each case: files to write under the copied goldilocks_dft, and the contract that must break (None: all kept).
CASES = {
    "clean": ({}, None),
    "upward import": ({"rules/__init__.py": "from goldilocks_dft import cli\n"}, "A layer never imports one above it"),
    "subpackage with no layer": ({"extras/__init__.py": ""}, "A layer never imports one above it"),
    "cycle": (
        {
            "structure/__init__.py": "from goldilocks_dft import assets\n",
            "assets/__init__.py": "from goldilocks_dft import structure\n",
        },
        "No cycle between subpackages",
    ),
    "private module": (
        {
            "ml/__init__.py": "",
            "ml/_weights.py": "X = 1\n",
            "codes/__init__.py": "from goldilocks_dft.ml import _weights\n",
        },
        "A module named _name is imported only inside its own package",
    ),
    "upward import for type checking only": (
        {"rules/__init__.py": "import typing\nif typing.TYPE_CHECKING:\n    from goldilocks_dft import cli\n"},
        None,
    ),
}


@pytest.mark.parametrize("case", CASES)
def test_planted_violation(tmp_path: Path, case: str) -> None:
    files, broken = CASES[case]
    package = tmp_path / "src" / "goldilocks_dft"
    shutil.copytree(REPO / "src" / "goldilocks_dft", package, ignore=shutil.ignore_patterns("__pycache__"))
    for name, code in files.items():
        (package / name).parent.mkdir(parents=True, exist_ok=True)
        (package / name).write_text(code)
    result = subprocess.run(
        [str(LINT_IMPORTS), "--config", str(REPO / "pyproject.toml"), "--no-cache"],
        cwd=tmp_path,
        env={"PYTHONPATH": str(tmp_path / "src"), "PATH": ""},
        capture_output=True,
        text=True,
        check=False,
    )
    if broken is None:
        assert result.returncode == 0, result.stdout + result.stderr
    else:
        assert result.returncode == 1, result.stdout + result.stderr
        assert f"{broken} BROKEN" in result.stdout
