"""Processes and shells (plan, PR 2).

Reads every Python file in the repository without running it, skipping hidden folders and __pycache__, and fails on:
- `shell=` given anything but the constant False, in any call, anywhere;
- inside src/goldilocks_dft/, outside the files in STARTERS, any way of starting a process: importing subprocess,
  multiprocessing or pty, or ProcessPoolExecutor from concurrent.futures; or using os.system, os.popen, os.fork*,
  os.exec*, os.spawn*, os.posix_spawn* or asyncio.create_subprocess_*.
A file that has to start processes is added to STARTERS with its reason, in the same commit.
Usage: python tools/checks/no_shell.py [repo-root]
"""

import ast
import os
import sys
from pathlib import Path

# Files in the package allowed to start processes, with the reason. None yet; E3 adds the worker frame.
STARTERS: dict[str, str] = {}
PACKAGE = "src/goldilocks_dft/"
PROCESS_MODULES = {"subprocess", "multiprocessing", "pty"}
OS_PREFIXES = ("system", "popen", "fork", "exec", "spawn", "posix_spawn")
ASYNCIO = {"create_subprocess_exec", "create_subprocess_shell"}


def starts_a_process(module: str, name: str) -> bool:
    """Whether `module.name` (os.system, asyncio.create_subprocess_exec, ...) starts a process."""
    if module == "os":
        return name.startswith(OS_PREFIXES)
    if module == "asyncio":
        return name in ASYNCIO
    return module == "concurrent.futures" and name == "ProcessPoolExecutor"


def process_starts(tree: ast.AST) -> list[tuple[int, str]]:
    found = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            found += [(node.lineno, a.name) for a in node.names if a.name.split(".")[0] in PROCESS_MODULES]
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            if node.module.split(".")[0] in PROCESS_MODULES:
                found.append((node.lineno, node.module))
            found += [
                (node.lineno, f"{node.module}.{a.name}") for a in node.names if starts_a_process(node.module, a.name)
            ]
        elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
            if starts_a_process(node.value.id, node.attr):
                found.append((node.lineno, f"{node.value.id}.{node.attr}"))
    return found


def shells(tree: ast.AST) -> list[int]:
    """Lines of calls whose `shell=` is anything but the constant False."""
    return [
        node.lineno
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        for k in node.keywords
        if k.arg == "shell" and not (isinstance(k.value, ast.Constant) and k.value.value is False)
    ]


def python_files(root: Path) -> list[Path]:
    files = []
    for folder, subfolders, names in os.walk(root):
        subfolders[:] = [d for d in subfolders if not d.startswith(".") and d != "__pycache__"]
        files += [Path(folder) / name for name in names if name.endswith(".py")]
    return sorted(files)


def problems(root: Path) -> tuple[list[str], int]:
    found = []
    files = python_files(root)
    for path in files:
        where = path.relative_to(root).as_posix()
        try:
            tree = ast.parse(path.read_bytes(), filename=where)
        except SyntaxError as error:
            found.append(f"{where}:{error.lineno}: cannot be parsed")
            continue
        found += [f"{where}:{line}: shell= is not False" for line in shells(tree)]
        if where.startswith(PACKAGE) and where not in STARTERS:
            found += [
                f"{where}:{line}: starts a process ({name}); not in STARTERS" for line, name in process_starts(tree)
            ]
    return found, len(files)


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[2]
    found, count = problems(root)
    for line in found:
        print(f"  {line}")
    if found:
        print("no-shell: the lines above start a process or a shell where none is allowed")
        return 1
    print(f"no-shell: ok ({count} files)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
