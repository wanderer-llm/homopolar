# Homopolar Generator Simulation

A simulation of a homopolar generator showing a conductive disc rotating in a magnetic field, generating voltage between center and rim, with ASCII visualization.

## Physics

The voltage generated is given by: **V = B × ω × r² / 2**

Where:
- **B** = magnetic field strength (Tesla)
- **ω** = angular velocity (rad/s)
- **r** = disc radius (meters)

## Components

- **Disc**: Represents the conductive rotating disc with radius and angular velocity
- **MagneticField**: Represents the uniform magnetic field with strength and direction
- **VoltageCalculator**: Calculates voltage, power, and current from disc and field parameters
- **Visualization**: ASCII art rendering of disc, meters, and formula display

## Running the Demo

```bash
python3 demo.py
```

The demo shows a 5-second simulation with a disc rotating at 50 rad/s in a 0.5 Tesla magnetic field, displaying:
- Rotating disc visualization
- Voltage meter showing generated voltage
- Power meter showing power output (with 1A current)
- The formula and calculation

## Running Tests

```bash
python3 -m pytest -q
```

All 66 tests cover the three main components and the demo script.
