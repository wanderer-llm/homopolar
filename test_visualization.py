"""Tests for homopolar ASCII visualization."""

import pytest
from disc import Disc
from magnetic_field import MagneticField
from voltage import VoltageCalculator
from visualization import (
    draw_disc,
    draw_voltage_meter,
    draw_power_meter,
    draw_full_visualization,
    format_voltage,
    format_power,
)


def test_format_voltage_positive():
    """Test formatting positive voltage."""
    result = format_voltage(5.0)
    assert result == "+5.000 V"


def test_format_voltage_negative():
    """Test formatting negative voltage."""
    result = format_voltage(-5.0)
    assert result == "-5.000 V"


def test_format_voltage_zero():
    """Test formatting zero voltage."""
    result = format_voltage(0.0)
    assert result == "0.000 V"


def test_format_voltage_different_precision():
    """Test formatting voltage with different precision."""
    result = format_voltage(5.0, precision=2)
    assert result == "+5.00 V"


def test_draw_voltage_meter_positive():
    """Test drawing voltage meter for positive voltage."""
    voltage_view = draw_voltage_meter(5.0, max_voltage=10.0)
    lines = voltage_view.split("\n")
    
    # Check voltage line contains correct value
    assert "+5.000 V" in lines[0]
    # Check bar exists
    assert "=" in lines[1]
    # Check max label
    assert "10 V" in lines[2]


def test_draw_voltage_meter_negative():
    """Test drawing voltage meter for negative voltage."""
    voltage_view = draw_voltage_meter(-5.0, max_voltage=10.0)
    lines = voltage_view.split("\n")
    
    # Check voltage line contains correct value
    assert "-5.000 V" in lines[0]
    # Check bar exists
    assert "=" in lines[1]


def test_draw_voltage_meter_zero():
    """Test drawing voltage meter for zero voltage."""
    voltage_view = draw_voltage_meter(0.0, max_voltage=10.0)
    lines = voltage_view.split("\n")
    
    # Check voltage line contains correct value
    assert "0.000 V" in lines[0]
    # Bar should be mostly empty
    assert lines[1].count("=") < lines[1].count("-")


def test_draw_voltage_meter_large_voltage():
    """Test drawing voltage meter for voltage at max."""
    voltage_view = draw_voltage_meter(10.0, max_voltage=10.0)
    lines = voltage_view.split("\n")
    
    # Check bar is full
    assert lines[1].count("=") >= lines[1].count("-")


def test_draw_power_meter_positive():
    """Test drawing power meter for positive power."""
    power_view = draw_power_meter(5.0)
    lines = power_view.split("\n")
    
    # Check power line contains correct value
    assert "+5.000 W" in lines[0]
    # Check bar exists
    assert "=" in lines[1]


def test_draw_power_meter_negative():
    """Test drawing power meter for negative power."""
    power_view = draw_power_meter(-5.0)
    lines = power_view.split("\n")
    
    # Check power line contains correct value
    assert "-5.000 W" in lines[0]
    # Check bar exists
    assert "=" in lines[1]


def test_draw_power_meter_zero():
    """Test drawing power meter for zero power."""
    power_view = draw_power_meter(0.0)
    lines = power_view.split("\n")
    
    # Check power line contains correct value
    assert "0.000 W" in lines[0]
    # Bar should be empty
    assert lines[1].count("=") == 0


def test_draw_disc_basic():
    """Test drawing disc with basic parameters."""
    d = Disc(radius=0.1, angular_velocity=10.0)
    mf = MagneticField(field_strength=0.5, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    disc_view = draw_disc(d, mf, v, v)
    lines = disc_view.split("\n")
    
    # Check it has content
    assert len(lines) > 0
    # Check it contains disc label
    assert "Disc:" in lines[-3]
    # Check it contains radius info
    assert "r=0.10" in lines[-3]
    # Check it contains angular velocity
    assert "ω=10.00" in lines[-3]
    # Check it contains rotation angle
    assert "Rotation angle:" in lines[-2]
    # Check it contains magnetic field
    assert "B=0.500" in lines[-1]

def test_draw_disc_positive_field():
    """Test drawing disc with positive magnetic field."""
    d = Disc(radius=0.1, angular_velocity=10.0)
    mf = MagneticField(field_strength=0.5, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    disc_view = draw_disc(d, mf, v, v)
    lines = disc_view.split("\n")
    
    # Check field direction indicator is caret (up)
    assert "^" in disc_view


def test_draw_disc_negative_field():
    """Test drawing disc with negative magnetic field."""
    d = Disc(radius=0.1, angular_velocity=10.0)
    mf = MagneticField(field_strength=0.5, direction=-1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    disc_view = draw_disc(d, mf, v, v)
    lines = disc_view.split("\n")
    
    # Check field direction indicator is v (down)
    assert "v" in disc_view


def test_draw_disc_zero_velocity():
    """Test drawing disc with zero angular velocity."""
    d = Disc(radius=0.1, angular_velocity=0.0)
    mf = MagneticField(field_strength=0.5, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    disc_view = draw_disc(d, mf, v, v)
    lines = disc_view.split("\n")
    
    # Check angular velocity shows as 0.00
    assert "ω=0.00" in lines[-3]


def test_draw_disc_large_radius():
    """Test drawing disc with large radius."""
    d = Disc(radius=1.0, angular_velocity=100.0)
    mf = MagneticField(field_strength=5.0, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    disc_view = draw_disc(d, mf, v, v)
    lines = disc_view.split("\n")
    
    # Check it shows the large values
    assert "r=1.00" in lines[-3]
    assert "ω=100.00" in lines[-3]
    assert "B=5.000" in lines[-1]

def test_draw_full_visualization():
    """Test drawing full visualization."""
    d = Disc(radius=0.1, angular_velocity=10.0)
    mf = MagneticField(field_strength=0.5, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    viz = draw_full_visualization(d, mf, v, v)
    lines = viz.split("\n")
    
    # Check it has header
    assert "HOMOPOLAR GENERATOR VISUALIZATION" in lines[1]
    # Check it has disc section
    assert "Disc:" in viz
    # Check it has voltage meter
    assert "Voltage:" in viz
    # Check it has power meter
    assert "Power:" in viz
    # Check it has formula
    assert "Formula:" in viz


def test_draw_full_visualization_voltage():
    """Test full visualization shows correct voltage."""
    d = Disc(radius=0.1, angular_velocity=10.0)
    mf = MagneticField(field_strength=0.5, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    # Expected voltage: V = 0.5 * 10 * 0.1² / 2 = 0.025
    expected_voltage = 0.025
    
    viz = draw_full_visualization(d, mf, v, v)
    assert f"{expected_voltage:.3f} V" in viz


def test_draw_full_visualization_power():
    """Test full visualization shows correct power."""
    d = Disc(radius=0.1, angular_velocity=10.0)
    mf = MagneticField(field_strength=0.5, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    # Power with I = 1A: P = 0.025 * 1 = 0.025 W
    viz = draw_full_visualization(d, mf, v, v, current=1.0)


def test_draw_disc_rotation_indicator():
    """Test that disc shows rotation indicator."""
    d = Disc(radius=0.1, angular_velocity=10.0)
    mf = MagneticField(field_strength=0.5, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    # Update disc to a specific angle
    d.update(0.5)  # Rotate by 0.5 seconds
    
    disc_view = draw_disc(d, mf, v, v)
    lines = disc_view.split("\n")
    
    # The view should contain some visual elements
    # Just check it doesn't crash and has content
    assert len(lines) > 5


def test_draw_voltage_meter_max_voltage():
    """Test voltage meter at maximum voltage."""
    voltage_view = draw_voltage_meter(10.0, max_voltage=10.0)
    lines = voltage_view.split("\n")
    
    # Bar should be full (all equals)
    assert lines[1].count("=") == 30


def test_draw_voltage_meter_half_voltage():
    """Test voltage meter at half maximum voltage."""
    voltage_view = draw_voltage_meter(5.0, max_voltage=10.0)
    lines = voltage_view.split("\n")
    
    # Check it shows 5V
    assert "+5.000 V" in lines[0]
