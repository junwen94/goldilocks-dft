"""goldilocks-dft: recommends DFT parameters, each with its source, and writes calculation inputs.

The subpackages and the imports allowed between them are listed in pyproject.toml, under [tool.importlinter]
(plan, owner's decision 10).
"""

from importlib.metadata import version

__version__ = version("goldilocks-dft")
