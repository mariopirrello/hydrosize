# HydroSize

Python tool for sizing and simulating hydraulic actuator circuits, from fixed-displacement pumps to load-sensing systems.
The results will be validated against a Simcenter Amesim model and laboratory measurements.

> Status: work in progress (phase 1 of 5).

## What works today

- **Unit conversions** (`src/hydrosize/units.py`): bar ↔ Pa, mm ↔ m, L/min ↔ m³/s, cm³ ↔ m³, rpm ↔ rad/s.
  All calculations run in SI units; conversions are used only for input and output.
- **Double-acting cylinder** (`src/hydrosize/cylinder.py`): given bore and rod diameters, it computes piston and annulus areas, extension and retraction forces, and rod velocities for a given flow rate.
- **Input check**: a rod diameter equal to or larger than the bore raises an error.
- **Positive-displacement pump** (`src/hydrosize/pump.py`): given displacement, angular velocity, difference of pressure and the volumetric and hydro-mechanic efficiency calculate theoretical and actual flow/torque and hydraulics/shaft power.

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
│   └── cylinder.py
├── tests/                # pytest test suite
└── examples/             # usage examples
```