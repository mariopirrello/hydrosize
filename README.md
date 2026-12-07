# HydroSize
![tests](https://github.com/mariopirrello/hydrosize/actions/workflows/tests.yml/badge.svg)

Python tool for sizing and simulating hydraulic actuator circuits, from fixed-displacement pumps to load-sensing systems.
The results will be validated against a Simcenter Amesim model and laboratory measurements.

> Status: work in progress (phase 2 of 5).

## What works today

- **Unit conversions** (`src/hydrosize/units.py`): bar ↔ Pa, mm ↔ m, L/min ↔ m³/s, cm³ ↔ m³, rpm ↔ rad/s.
  All calculations run in SI units; conversions are used only for input and output.
- **Double-acting cylinder** (`src/hydrosize/cylinder.py`): given bore and rod diameters, it computes piston and annulus areas, extension and retraction forces, and rod velocities for a given flow rate.
- **Input check**: a rod diameter equal to or larger than the bore raises an error.
- **Positive-displacement pump** (`src/hydrosize/pump.py`): given displacement, angular velocity, pressure differential, and volumetric and hydromechanical efficiencies, it computes theoretical and actual flow and torque, hydraulic power and shaft power. Invalid inputs (negative values, efficiencies outside (0, 1]) raise an error.

## Reference case

The boom circuit of a JCB JS180 excavator, modelled in Simcenter Amesim in my BSc thesis (Politecnico di Torino):

- two boom cylinders in parallel: bore 115 mm, rod 80 mm, stroke 1184 mm;
- fixed-displacement pump: 224 cm³/rev (equivalent to the two Kawasaki K3V112DTP pumps of the machine);
- relief valve set at 330 bar, meter-out flow control on extension.

## Project structure

```
hydrosize/
├── pyproject.toml        # package metadata and dependencies
├── src/hydrosize/        # the package
│   ├── units.py
│   |── cylinder.py
|   └──pump.py

├── tests/                # pytest test suite
└── examples/             # usage examples
```

## Installation and tests

Requires Python 3.10 or later. On Windows:

```
git clone https://github.com/mariopirrello/hydrosize.git
cd hydrosize
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
pytest
```

All tests should pass. To see the package in use, run:

```
python examples/cylinder_example.py
```

## Roadmap

- [x] Unit conversions and cylinder module, with tests
- [x] Pump module
- [ ] Pipes and valves, static sizing
- [ ] Dynamic simulation: fixed-displacement circuit, then load-sensing
- [ ] Validation against the Amesim model of my thesis and laboratory data
- [ ] Streamlit web app

## License

MIT, see [LICENSE](LICENSE).