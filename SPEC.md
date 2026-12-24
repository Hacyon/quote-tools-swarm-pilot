# quote-tools — swarm pilot spec

A tiny public-data utilities library for commodity quote analysis.
Three independent modules live in `src/`. Each module currently contains
function stubs raising `NotImplementedError`, plus a test module in `tests/`
that defines the exact expected behaviour.

## Task
Implement all three modules so that every test passes:

1. `src/units.py` — unit conversions (bushels <-> metric tonnes for soy,
   corn, wheat; cents/bushel -> USD/tonne).
2. `src/spread.py` — calendar spread helpers (spread series, spread change,
   carry per month).
3. `src/seasonality.py` — monthly seasonal index from a dated price series
   (index = month mean / overall mean * 100), plus peak/trough month lookup.

## Rules
- Pure standard library only, no third-party packages.
- Do not modify anything under `tests/`.
- Keep function signatures exactly as given in the stubs.
- All tests must pass with `python -m pytest tests/ -q`.
