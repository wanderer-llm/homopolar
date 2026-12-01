#!/usr/bin/env python3
"""Demo script for homopolar generator simulation.

Shows a rotating disc in a magnetic field with ASCII visualization
of voltage and power output over time.
"""

import sys
import time

from disc import Disc
from magnetic_field import MagneticField
from voltage import VoltageCalculator
from visualization import draw_full_visualization


def main():
    """Run the homopolar generator simulation."""
    # Create components
    disc = Disc(radius=0.1, angular_velocity=50.0)  # 0.1m radius, 50 rad/s
    magnetic_field = MagneticField(field_strength=0.5, direction=1)
    voltage_calc = VoltageCalculator(disc=disc, magnetic_field=magnetic_field)
    
    print("Homopolar Generator Simulation")
    print("=" * 50)
    print()
    print("This shows voltage generation from a rotating disc")
    print("in a magnetic field. Voltage: V = B * ω * r² / 2")
    print()
    
    # Run simulation for 10 seconds at 0.1s intervals
    num_steps = 100
    time_step = 0.1
    
    for i in range(num_steps):
        # Update disc rotation
        disc.update(time_step)
        
        # Calculate voltage and power (with I=1A for display)
        v = voltage_calc.calculate_voltage()
        p = voltage_calc.get_power(current=1.0)
        
        # Draw visualization
        viz = draw_full_visualization(disc, magnetic_field, voltage_calc, p, current=1.0)
        print(viz)
        
        # Small delay to make it readable
        time.sleep(0.2)
    
    print()
    print("Simulation complete.")


if __name__ == "__main__":
    main()
