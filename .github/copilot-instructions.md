# Copilot Instructions for `units`

Trust these instructions. Only search the codebase if information here is incomplete or found to be incorrect.

---

## What this repo does

`units` is a pure-Python library (no extension modules) for working with physical units, quantities, and conversions. It exposes four public symbols: `unit()`, `quantity()`, `convert()`, and the `NamedUnit` enum, plus the `Unit` and `Quantity` classes.

---

## Tech stack

| Concern | Tool / Version |
|---|---|
| Language | Python 3.13 (`.venv` is Python 3.13.1; system Python may differ) |
| Package manager | **uv** (≥ 0.9) |
| Build backend | hatchling |
| Test runner | pytest |
| Type checker | mypy (not installed in the venv; run ad-hoc via `uv run --with mypy`) |
| Linter | pylint (not installed in the venv; run ad-hoc via `uv run --with pylint`) |
| Source layout | `src/` layout – package root is `src/units/` |

The venv is at `.venv/`. **Always use `uv run <cmd>`** so the correct interpreter and `PYTHONPATH` are used automatically. Do not invoke `.venv/Scripts/python` directly.

---

## Bootstrap (do once per clean clone)

```bash
uv sync
```

This installs all runtime and dev dependencies declared in `pyproject.toml` into `.venv/` and builds the editable `units` package. No further environment setup is needed.

---

## Running tests (always do this after any code change)

```bash
uv run pytest
```

- 155 tests, completes in ≈ 0.3 s.
- Test files live in `tests/`, named `test_<module>.py`.
- pytest config is in `pyproject.toml` under `[tool.pytest.ini_options]` (`testpaths = ["tests"]`).
- **All 155 tests must pass before a PR is considered valid.** There is no CI pipeline file in `.github/workflows/`; validation is manual via this command.

---

## Running the demo

```bash
uv run python -m units
```

Executes `src/units/__main__.py` – a script that exercises the full public API. Useful for smoke-testing after changes.

---

## Type checking (optional, not gating)

mypy is not included in the venv. Run ad-hoc:

```bash
uv run --with mypy mypy --ignore-missing-imports src/units/
```

**Known issue:** `mypy.ini` contains `python_path = src` which mypy ≥ 1.0 does not recognise, so mypy always prints a warning `Unrecognized option: python_path`. This is a pre-existing configuration defect; do not attempt to fix it unless asked. The double-module-name error (`src.units.unit` vs `units.unit`) also appears when running mypy on the whole `src/` directory; target `src/units/` directly to reduce noise.

---

## Linting (optional, not gating)

pylint is not included in the venv. Run ad-hoc:

```bash
uv run --with pylint pylint --rcfile=.pylintrc src/units/
```

Current rating: **9.63/10**. pylint exits with code 1 even at this score (exit code 0 requires a perfect 10). This is expected; do not treat pylint exit code 1 as a build failure.

**Known pylint issue:** `src/units/convert.py` imports `units.categories` which does not exist yet (it is a planned refactor); pylint reports `E0401` / `E0611` for that file. This is a pre-existing issue.

---

## Project layout

```
pyproject.toml          # project metadata, dependencies, pytest config
mypy.ini                # mypy config (python_path = src — partially broken, see above)
pyrightconfig.json      # Pyright config (extraPaths: ["src"])
.pylintrc               # pylint config (init-hook adds src to sys.path)
uv.lock                 # locked dependency manifest
src/
  units/
    __init__.py         # public API: unit(), quantity(), convert(), NamedUnit, Unit, Quantity
    __main__.py         # demo / smoke-test script
    unit.py             # Unit dataclass + parse_units(), cancel_units(), factory()
    named_unit.py       # NamedUnit (StrEnum) + Category (Enum)
    quantity.py         # Quantity dataclass with arithmetic operators
    conversion.py       # convert() dispatcher — used by __init__ and quantity.py
    convert.py          # alternate conversion module (imports units.categories — WIP)
    length.py           # length conversion table + convert()
    area.py             # area conversion table + convert()
    volume.py           # volume conversion table + convert()
    time.py             # time conversion table + convert()
    py.typed            # PEP 561 marker
tests/
  test_unit.py          # 38 tests for Unit
  test_quantity.py      # 47 tests for Quantity
  test_length.py        # 16 tests for length conversions
  test_area.py          # 11 tests for area conversions
  test_volume.py        # 14 tests for volume conversions
  test_time.py          # 13 tests for time conversions
  test_conversion.py    # 8 tests for the conversion dispatcher
  test_named_unit.py    # 6 tests for NamedUnit enum
docs/
  agents/               # Agent-skill docs (domain.md, issue-tracker.md, triage-labels.md)
.github/
  skills/               # Copilot skill definitions (read-only reference material)
api_examples.py         # Additional API usage examples (not part of test suite)
```

---

## Key architectural facts

- **`src/` layout**: all imports inside the package use `from units.X import Y`. The `src/` prefix is only for the filesystem; it is never used in import paths. All tooling (`pytest`, `pylint`, `pyright`, `mypy`) is configured to add `src/` to the search path.
- **Two conversion entry points**: `conversion.py` is the active dispatcher used by `__init__` and `quantity.py`. `convert.py` is a parallel in-progress refactor that imports a not-yet-existing `units.categories` module — do not use `convert.py` as the canonical conversion path.
- **`NamedUnit` is a `StrEnum`**: values are the unit abbreviation strings (e.g. `NamedUnit.METER == "m"`). The `.category` property returns the matching `Category` enum value.
- **No GitHub Actions / CI workflow files exist** in this repo. All validation is done locally with `uv run pytest`.
- **Runtime dependency**: only `multipledispatch>=0.6.0,<0.7`. The package has no other third-party runtime dependencies.
- **`value_base`**: `Quantity` has an optional `value_base: float = 1.0` field. `quantity.normal_value` returns `value * value_base`. Arithmetic preserves `value_base` when the units don't change.
