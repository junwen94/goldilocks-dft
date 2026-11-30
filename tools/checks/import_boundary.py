# Adapted from junwen94/goldilocks-workbench tools/checks/import_boundary.py @ 1abe961 (same holder): the same reading
# of imports, with this repository's rules in place of the Workbench's packages and forms.
"""Import boundary (AGENTS.md, rules 3 and 10).

Reads every Python file in the repository without running it, and fails on:
- an import of AiiDA or an AiiDA plugin (aiida, aiida_*), goldilocks_core or goldilocks_ml (rule 3);
- any dynamic import (__import__, importlib.import_module) inside src/goldilocks_dft/, whatever the name, because
  import-linter cannot see it and the module contract would miss it (rule 10).
Elsewhere a dynamic import by a constant name counts as an import of that name, also under another name
(`from importlib import import_module as im`) and with the name as a keyword (`import_module(name="x")`).
Skipped: hidden folders and __pycache__ at every level, and tools/reference/, whose own locked environments call
goldilocks-ml and AiiDA on purpose and are never packaged (plan, E6 and E10).
Usage: python tools/checks/import_boundary.py [repo-root]
"""

import ast
import os
import sys
from pathlib import Path

FORBIDDEN = {
    "aiida": "AiiDA (AGENTS.md, rule 3)",
    "goldilocks_core": "goldilocks-core, read but never imported (AGENTS.md, rule 3)",
    "goldilocks_ml": "goldilocks-ml, read but never imported (AGENTS.md, rule 3)",
}
PACKAGE = "src/goldilocks_dft/"
EXEMPT = "tools/reference"
DYNAMIC = ("__import__", "import_module")


def dynamic_import_names(tree: ast.AST) -> set[str]:
    """Names that call __import__ or importlib.import_module in this tree, including names given with `as`."""
    names = set(DYNAMIC)
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.level == 0 and node.module in ("importlib", "builtins"):
            names |= {alias.asname or alias.name for alias in node.names if alias.name in DYNAMIC}
    return names


def module_argument(call: ast.Call) -> str | None:
    """The module name given to __import__ or import_module as a string, positionally or as `name=`."""
    first = call.args[0] if call.args else next((k.value for k in call.keywords if k.arg == "name"), None)
    if isinstance(first, ast.Constant) and isinstance(first.value, str):
        return first.value
    return None


def scan(tree: ast.AST) -> tuple[list[tuple[int, str]], list[int]]:
    """Every absolute import as (line, dotted name), and the lines of every dynamic import call."""
    imports: list[tuple[int, str]] = []
    dynamic_lines: list[int] = []
    dynamic = dynamic_import_names(tree)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports += [(node.lineno, alias.name) for alias in node.names]
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            imports.append((node.lineno, node.module))
        elif isinstance(node, ast.Call):
            func = node.func
            if (isinstance(func, ast.Name) and func.id in dynamic) or (
                isinstance(func, ast.Attribute) and func.attr in DYNAMIC
            ):
                dynamic_lines.append(node.lineno)
                name = module_argument(node)
                if name:
                    imports.append((node.lineno, name))
    return imports, dynamic_lines


def reason(name: str) -> str | None:
    top = name.split(".")[0]
    if top in FORBIDDEN:
        return FORBIDDEN[top]
    if top.startswith("aiida_"):
        return "an AiiDA plugin (AGENTS.md, rule 3)"
    return None


def python_files(root: Path) -> list[Path]:
    """Every Python file under root, except in hidden folders, __pycache__ and tools/reference/."""
    files = []
    for folder, subfolders, names in os.walk(root):
        here = Path(folder).relative_to(root)
        subfolders[:] = [
            d for d in subfolders if not d.startswith(".") and d != "__pycache__" and (here / d).as_posix() != EXEMPT
        ]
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
        imports, dynamic_lines = scan(tree)
        for line, name in imports:
            why = reason(name)
            if why:
                found.append(f"{where}:{line}: imports {name}: {why}")
        if where.startswith(PACKAGE):
            found += [f"{where}:{line}: a dynamic import in the package (AGENTS.md, rule 10)" for line in dynamic_lines]
    return found, len(files)


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[2]
    found, count = problems(root)
    for line in found:
        print(f"  {line}")
    if found:
        print("import-boundary: the imports above cross the boundary")
        return 1
    print(f"import-boundary: ok ({count} files)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
