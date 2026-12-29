# Automated Testing

A Python project for learning test-driven development (TDD), automated testing, packaging, and code quality. This README is a reference for the project's `pyproject.toml` configuration.


[![Tests](https://github.com/colemanmatey/python-tdd/actions/workflows/tests.yml/badge.svg)](https://github.com/colemanmatey/python-tdd/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.14%20%7C%203.15%20%7C%203.16-blue?logo=python&logoColor=white)
![pytest](https://img.shields.io/badge/tests-pytest-blue?logo=pytest)
![tox-uv](https://img.shields.io/badge/test%20runner-tox--uv-blue)
![Ruff](https://img.shields.io/badge/lint-Ruff-blue)
![Mypy](https://img.shields.io/badge/types-Mypy-blue)
![Ubuntu](https://img.shields.io/badge/Ubuntu-supported-E95420?logo=ubuntu&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-supported-0078D4?logo=windows&logoColor=white)
![macOS](https://img.shields.io/badge/macOS-supported-000000?logo=apple&logoColor=white)
[![License](https://img.shields.io/github/license/colemanmatey/python-tdd)](https://github.com/colemanmatey/python-tdd/blob/main/LICENSE)
[![Last Commit](https://img.shields.io/github/last-commit/colemanmatey/python-tdd)](https://github.com/colemanmatey/python-tdd/commits)
[![Issues](https://img.shields.io/github/issues/colemanmatey/python-tdd)](https://github.com/colemanmatey/python-tdd/issues)


## Quick start

```bash
uv sync                         # Install the project and development dependencies
uv run pytest                   # Run tests with coverage
uv run tox -e lint             # Check lint and formatting, without editing files
uv run tox -e format           # Apply supported Ruff fixes and formatting
uv run tox -e type             # Run mypy in tox
uv run tox -e 3.14             # Run tests under Python 3.14
uv build                        # Build a wheel and source distribution
```

> Run these commands from the project root. `uv run tox` requires tox and its provisioning dependencies; `[tool.tox].requires` includes `tox-uv` for that purpose.

## 1. What is `pyproject.toml`?

It is the central TOML configuration file for package metadata, the build backend, development dependencies, and tools such as pytest, Ruff, mypy, and tox. TOML sections are introduced by headers like `[project]` and `[tool.ruff]`.

## 2. Project metadata: `[project]`

| Key | Current value | Meaning |
| --- | --- | --- |
| `name` | `automated-testing` | Distribution/package installation name. |
| `version` | `0.1.0` | Current package version. |
| `description` | `Add your description here` | Placeholder to replace with a real summary. |
| `readme` | `README.md` | Documentation included in package metadata. |
| `authors` | Coleman Matey | Author name and email metadata. |
| `requires-python` | `>=3.14` | Minimum supported Python version; it does not guarantee future versions work. |
| `dependencies` | `[]` | No declared runtime dependencies. |

### CLI entry point: `[project.scripts]`

```toml
[project.scripts]
automated-testing = "automated_testing:main"
```

This registers a command called `automated-testing` that calls `main` from the importable `automated_testing` package:

```bash
uv run automated-testing
```

If `main()` exists only in `src/automated_testing/__main__.py`, either expose it in `src/automated_testing/__init__.py` or change the entry point to `automated_testing.__main__:main`. The command name and Python import path are different things.

## 3. Packaging: `[build-system]`

```toml
[build-system]
requires = ["uv_build>=0.13.13,<0.14.0"]
build-backend = "uv_build"
```

- `requires` specifies which versions of the build backend can be used: at least `0.13.13`, below `0.14.0`.
- `build-backend` selects `uv_build` to create installable artifacts.
- `uv build` creates a wheel (`.whl`) and source distribution (`.tar.gz`) in `dist/` by default.
- The build backend is distinct from the `uv` dependency manager.

## 4. Dependencies: `[dependency-groups]`

```toml
[dependency-groups]
dev = [
    "mypy>=2.5.0",
    "pytest>=9.2.0",
    "pytest-cov>=7.1.0",
    "ruff>=0.17.8",
    "tox>=4.71.1",
]
```

| Tool | Job |
| --- | --- |
| `mypy` | Analyze type annotations without running the program. |
| `pytest` | Discover and run tests. |
| `pytest-cov` | Measure code exercised by tests. |
| `ruff` | Lint, sort imports, and format code. |
| `tox` | Create isolated environments and run configured commands. |

These are development tools, not runtime requirements in `[project].dependencies`. Version constraints with `>=` are lower bounds, not exact pins. The `uv.lock` file records resolved versions.

```bash
uv sync                    # Synchronize dependencies
uv add --dev package-name # Add a development tool
uv remove --dev package-name
uv tree                    # Inspect dependency graph
uv lock --upgrade          # Re-resolve with upgrades
```

## 5. Testing: `[tool.pytest]`

```toml
[tool.pytest]
minversion = "9.0"
testpaths = ["tests"]
pythonpath = ["src"]
python_files = ["test_*.py"]
addopts = [
    "--cov=automated_testing",
    "--cov-report=term",
]
```

| Setting | Meaning |
| --- | --- |
| `minversion` | Require pytest 9.0 or newer. |
| `testpaths` | Search `tests/` by default. |
| `pythonpath` | Add `src/` to the test import path. |
| `python_files` | Collect files such as `test_calculator.py`. |
| `addopts` | Add coverage flags to normal pytest runs. |

```bash
uv run pytest                             # All tests, terminal coverage
uv run pytest -v                          # Verbose test names
uv run pytest tests/unit/test_calculator.py
uv run pytest -k calculator               # Select by name
uv run pytest -x                          # Stop at first failure
uv run pytest --cov-report=html           # Generate htmlcov/index.html
```

Coverage reports what code was executed; high coverage does **not** prove the tests are correct or exhaustive.

**Important tox difference:** The tox test command is `pytest -o addopts=`, which clears pytest's default `addopts` for that invocation. Therefore, `uv run pytest` includes your coverage options, but `uv run tox -e 3.14` does not collect coverage from those defaults. Remove `-o addopts=` if you want tox runs to use the configured coverage options.

## 6. Linting and formatting: `[tool.ruff]`

```toml
[tool.ruff]
line-length = 79
target-version = "py314"

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP", "SIM"]
ignore = ["E501"]
```

- `line-length = 79` sets Ruff's preferred formatting width; some lines may still exceed it.
- `target-version = "py314"` tells Ruff to use Python 3.14 syntax compatibility when applying relevant rules.
- `select` enables families of lint checks.
- `ignore = ["E501"]` disables the line-too-long lint diagnostic, even though the formatter still uses the preferred line length.

| Prefix | Origin | What it checks |
| --- | --- | --- |
| `E` | pycodestyle | Style errors. |
| `F` | Pyflakes | Unused imports, undefined names, and related mistakes. |
| `I` | isort | Import ordering and grouping. |
| `B` | flake8-bugbear | Suspicious patterns such as mutable default arguments. |
| `UP` | pyupgrade | Outdated syntax that can be modernized. |
| `SIM` | flake8-simplify | Unnecessarily complex expressions or control flow. |

Examples:

```python
# F401: unused import
import os

# B006: mutable default argument
# Avoid: def collect(item, items=[]): ...

# SIM103: simplify a boolean return
# Instead of if condition: return True; else: return False
return bool(condition)
```

### Ruff commands

```bash
uv run ruff check .              # Check lint rules
uv run ruff check --fix .        # Fix supported lint violations
uv run ruff format --check .     # Check formatting without edits
uv run ruff format .             # Rewrite files in Ruff's format
```

**README caveat:** Recent Ruff versions can format Python fenced code blocks in Markdown. If your README intentionally contains bad formatting examples, preserve them by adding:

```toml
[tool.ruff.format]
exclude = ["*.md"]
```

## 7. Type checking: `[tool.mypy]`

```toml
[tool.mypy]
python_version = "3.14"
files = ["src", "tests"]
mypy_path = "src"
explicit_package_bases = true
strict = true
```

| Setting | Meaning |
| --- | --- |
| `python_version` | Analyze using Python 3.14 language assumptions. |
| `files` | Default directories checked when no paths are passed. |
| `mypy_path` | Look for imports under `src/`. |
| `explicit_package_bases` | Use configured package roots to determine module names. |
| `strict` | Enable mypy's stricter checks, including stronger annotation requirements. |

```bash
uv run mypy               # Use configured `files`
uv run mypy src tests     # Explicitly check both directories
uv run tox -e type       # Run the tox type-check environment
```

Type checking complements tests but does not replace them. Also note that your tox command `mypy .` passes an explicit directory; it is not identical to running mypy without arguments and relying on `files = ["src", "tests"]`.

## 8. Environment automation: `[tool.tox]`

```toml
[tool.tox]
requires = ["tox>=4.71", "tox-uv"]
env_list = ["3.14", "3.15", "3.16"]
```

- `requires` specifies tox provisioning requirements. `tox-uv` integrates uv with tox.
- `env_list` defines which environments run by default when no `-e` is specified.
- The selected Python interpreters must be available or discoverable for their environments to run. Future Python versions may also expose incompatibilities in dependencies or your code.

### Shared test environment: `[tool.tox.env_run_base]`

```toml
[tool.tox.env_run_base]
deps = ["pytest", "pytest-cov"]
commands = [["pytest", "-o", "addopts="]]
```

The numbered Python environments inherit these settings. Tox installs the test dependencies and runs pytest. The `-o addopts=` override disables the normal pytest coverage flags as noted above.

### Lint environment: `[tool.tox.env.lint]`

```toml
[tool.tox.env.lint]
description = "Check linting and formatting"
skip_install = true
deps = ["ruff"]
commands = [
    ["ruff", "check", "."],
    ["ruff", "format", "--check", "."],
]
```

Run `uv run tox -e lint`. This checks code without modifying it, making it suitable for CI. `skip_install = true` means tox need not install the project package into this environment.

### Fix environment: `[tool.tox.env.format]`

```toml
[tool.tox.env.format]
description = "Automatically fix linting and formatting"
skip_install = true
deps = ["ruff"]
commands = [
    ["ruff", "check", "--fix", "."],
    ["ruff", "format", "."],
]
```

Run `uv run tox -e format`. It **modifies files** by applying safe, supported lint fixes and formatting. Review the changes before committing. Some lint problems still require manual edits.

### Type environment: `[tool.tox.env.type]`

```toml
[tool.tox.env.type]
deps = ["mypy", "pytest"]
commands = [["mypy", "."]]
```

Run `uv run tox -e type`. This checks types using mypy in an isolated tox environment. `pytest` is installed here as a dependency but tests are not executed by this command.

### Useful tox commands

```bash
uv run tox -e 3.14             # Tests on Python 3.14
uv run tox -e 3.15             # Tests on Python 3.15, if available
uv run tox -e 3.16             # Tests on Python 3.16, if available
uv run tox -e lint             # Read-only quality checks
uv run tox -e format           # Apply automatic fixes
uv run tox -e type             # Type check
uv run tox -e lint,type        # Run two named environments
uv run tox                     # Run default env_list only
```

**Remember:** `lint`, `format`, and `type` are not in `env_list`, so plain `uv run tox` does not run them.

## 9. Suggested development workflow

1. Make a small change and write a test (TDD: red, green, refactor).
2. Run `uv run pytest` for immediate feedback and coverage.
3. Run `uv run tox -e format` to fix style and formatting.
4. Review the file changes.
5. Run `uv run tox -e lint` and `uv run tox -e type`.
6. Run `uv run tox -e 3.14` or the full configured Python matrix when the interpreters are available.
7. Commit code, tests, and relevant lockfile changes.

## 10. Configuration checklist

- [ ] Replace the placeholder project description.
- [ ] Confirm the `automated_testing:main` entry point exists.
- [ ] Decide whether tox test runs should also report coverage; remove `-o addopts=` if so.
- [ ] Consider excluding Markdown from Ruff formatting to preserve intentionally bad examples.
- [ ] Verify that Python 3.15 and 3.16 are available before relying on those tox environments.
- [ ] Keep dependency constraints and the lockfile updated.

## References

- [uv project configuration](https://docs.astral.sh/uv/concepts/projects/config/)
- [uv build backend](https://docs.astral.sh/uv/concepts/build-backend/)
- [pytest configuration](https://docs.pytest.org/en/stable/reference/customize.html)
- [Ruff rules](https://docs.astral.sh/ruff/rules/)
- [Ruff formatter](https://docs.astral.sh/ruff/formatter/)
- [mypy configuration](https://mypy.readthedocs.io/en/stable/config_file.html)
- [tox documentation](https://tox.wiki/)
