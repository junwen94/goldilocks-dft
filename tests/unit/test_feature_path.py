"""The ML feature path matches the golden reference environment (plan, PR 2; owner's decision 5)."""

import sys
import tomllib
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
# The libraries whose versions can change a feature or a prediction (plan, "Inputs checked", the two locks).
FEATURE_PATH = (
    "ase",
    "dscribe",
    "e3nn",
    "mace-torch",
    "matminer",
    "numpy",
    "pymatgen",
    "pymatgen-core",
    "scikit-learn",
    "scipy",
    "sklearn-quantile",
    "sphericart-torch",
    "spglib",
    "torch",
    "torch-geometric",
)
# The only allowed difference: spinforge 1.0.0 needs pymatgen-core>=2026.7.16, and the lowest such release is pinned
# (owner's decision 5).
ALLOWED = {"pymatgen-core": "2026.7.16"}


def locked(lock: Path) -> dict[str, set[str]]:
    """Every package in a uv lock, with its versions (torch has one per platform)."""
    versions: dict[str, set[str]] = {}
    for package in tomllib.loads(lock.read_text())["package"]:
        versions.setdefault(package["name"], set()).add(package["version"])
    return versions


@pytest.mark.parametrize("name", FEATURE_PATH)
def test_feature_path_version_equals_the_reference(name: str) -> None:
    ours = locked(REPO / "uv.lock")
    reference = locked(REPO / "tools" / "reference" / "golden" / "uv.lock")
    assert name in ours and name in reference
    assert ours[name] == ({ALLOWED[name]} if name in ALLOWED else reference[name])


def test_torch_is_the_cpu_build_on_linux_and_the_pypi_build_on_macos() -> None:
    assert locked(REPO / "uv.lock")["torch"] == {"2.13.0", "2.13.0+cpu"}


@pytest.mark.skipif(sys.platform != "linux", reason="the CPU index serves Linux only")
def test_installed_torch_is_the_cpu_build() -> None:
    import torch

    assert torch.__version__.endswith("+cpu")
