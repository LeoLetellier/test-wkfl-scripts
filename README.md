# Test-Wkfl-Scripts

Workflow pattern for python scripts install and batch processing

## 1 - Setting up unit CLI tools

Either single entry point with subcommands, and register them in pyproject.toml, or put them ion scripts directory. They will be fetch from `[tool.hatch.build.targets.wheel.shared-scripts]`.

To register scripts, need entry-point

[project.scripts]
foo = "scripts.foo:main"
bar = "scripts.bar:main"

or with hatch

[tool.hatch.build.targets.wheel.shared-scripts]
"scripts" = "."


## 2 - Use unit CLI in batch processing using Snakemake

Create a workflow file `.smk` in the workflows directory.

## 3 - Install as tool to reach corresponding venv

To uv install somewhere specific:

PREFIX=/opt/tools/mytools/1.0
UV_TOOL_DIR=$PREFIX/venvs \
UV_TOOL_BIN_DIR=$PREFIX/bin \
UV_PYTHON_INSTALL_DIR=$PREFIX/python \
UV_PYTHON_BIN_DIR=$PREFIX/python-bin \
uv tool install --force /path/to/repo

Here, use the script

./install_local.sh ./install

## 4 - Integrate with a ModuleFile to reach PATH

to make module files (lua)

local prefix = "/opt/tools/mytools/1.0"
whatis("My tools 1.0")
prepend_path("PATH", pathJoin(prefix, "bin"))


# Other

## VS Code settings

Run ruff and snakefmt automatically on save

## Ruff toml

Parameters for ruff (formatting, linting, ...)

## Tests

Tests for the src lib

```sh
uv sync --dev
uv run pytest
```

## Examples

Show how the lib / the cli should be used
