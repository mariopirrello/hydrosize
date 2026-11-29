# HydroSize

Python tool for sizing hydraulic load-sensing systems, to be validated against a Simcenter Amesim model.

> Status: work in progress (phase 1 of 5).

## What works today

- **Double-acting cylinder** (`src/hydrosize/cylinder.py`): given bore and rod diameters, it computes piston and annulus areas, extension and retraction forces, and rod speeds for a given flow rate.
- Input check: a rod diameter equal to or larger than the bore raises an error.
- Reference case: the boom cylinder of a JCB JS180 excavator (bore 115 mm, rod 80 mm, 343 bar).

## Run the tests

Requires Python 3.10 or later. On Windows:

```
git clone https://github.com/Pirrex11/hydrosize.git
cd hydrosize
python -m venv .venv
.venv\Scripts\activate
pip install pytest
python -m pytest
```

All tests should pass.

## Roadmap

- [x] Cylinder module with tests
- [ ] Pump module
- [ ] Pipes and valve, static sizing
- [ ] Load-sensing dynamic simulation
- [ ] Validation against the Simcenter Amesim model of my BSc thesis
- [ ] Streamlit web app