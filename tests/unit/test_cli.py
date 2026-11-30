"""The goldilocks-dft command (plan, PR 2)."""

from importlib.metadata import version

import pytest

from goldilocks_dft.cli import main


def test_version_prints_the_installed_version(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exit_info:
        main(["--version"])
    assert exit_info.value.code == 0
    assert capsys.readouterr().out == f"goldilocks-dft {version('goldilocks-dft')}\n"


def test_no_arguments_prints_help_and_succeeds(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([]) == 0
    assert "usage: goldilocks-dft" in capsys.readouterr().out
