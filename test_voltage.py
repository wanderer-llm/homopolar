"""Tests for homopolar voltage calculation."""

import pytest
from disc import Disc
from magnetic_field import MagneticField
from voltage import VoltageCalculator


def test_voltage_calculator_no_disc():
    """Test voltage calculation with no disc."""
    v = VoltageCalculator()
    assert v.calculate_voltage() == 0.0


def test_voltage_calculator_no_field():
    """Test voltage calculation with no magnetic field."""
    d = Disc()
    v = VoltageCalculator(disc=d)
    assert v.calculate_voltage() == 0.0


def test_voltage_calculation_basic():
    """Test basic voltage calculation."""
    d = Disc(radius=0.1, angular_velocity=10.0)
    mf = MagneticField(field_strength=0.5, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    # V = B * ω * r² / 2 = 0.5 * 10 * 0.1² / 2 = 0.5 * 10 * 0.01 / 2 = 0.025
    expected_voltage = 0.5 * 10.0 * (0.1 ** 2) / 2.0
    assert abs(v.calculate_voltage() - expected_voltage) < 0.001


def test_voltage_calculation_different_radius():
    """Test voltage calculation with different radius."""
    d = Disc(radius=0.2, angular_velocity=10.0)
    mf = MagneticField(field_strength=0.5, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    # V = 0.5 * 10 * 0.2² / 2 = 0.5 * 10 * 0.04 / 2 = 0.1
    expected_voltage = 0.5 * 10.0 * (0.2 ** 2) / 2.0
    assert abs(v.calculate_voltage() - expected_voltage) < 0.001


def test_voltage_calculation_different_velocity():
    """Test voltage calculation with different angular velocity."""
    d = Disc(radius=0.1, angular_velocity=20.0)
    mf = MagneticField(field_strength=0.5, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    # V = 0.5 * 20 * 0.1² / 2 = 0.5 * 20 * 0.01 / 2 = 0.05
    expected_voltage = 0.5 * 20.0 * (0.1 ** 2) / 2.0
    assert abs(v.calculate_voltage() - expected_voltage) < 0.001


def test_voltage_calculation_different_field():
    """Test voltage calculation with different magnetic field."""
    d = Disc(radius=0.1, angular_velocity=10.0)
    mf = MagneticField(field_strength=1.0, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    # V = 1.0 * 10 * 0.1² / 2 = 1.0 * 10 * 0.01 / 2 = 0.05
    expected_voltage = 1.0 * 10.0 * (0.1 ** 2) / 2.0
    assert abs(v.calculate_voltage() - expected_voltage) < 0.001


def test_voltage_calculation_negative_field():
    """Test voltage calculation with negative field direction."""
    d = Disc(radius=0.1, angular_velocity=10.0)
    mf = MagneticField(field_strength=0.5, direction=-1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    # Voltage magnitude should be the same (direction doesn't affect magnitude)
    expected_voltage = 0.5 * 10.0 * (0.1 ** 2) / 2.0
    assert abs(v.calculate_voltage() - expected_voltage) < 0.001


def test_voltage_calculation_power():
    """Test power calculation."""
    d = Disc(radius=0.1, angular_velocity=10.0)
    mf = MagneticField(field_strength=0.5, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    # V = 0.025, P = V * I = 0.025 * 1.0 = 0.025
    power = v.get_power(current=1.0)
    expected_power = 0.025 * 1.0
    assert abs(power - expected_power) < 0.001


def test_voltage_calculation_power_none():
    """Test power calculation with None current."""
    d = Disc(radius=0.1, angular_velocity=10.0)
    mf = MagneticField(field_strength=0.5, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    power = v.get_power()
    assert power == 0.0


def test_voltage_calculation_current():
    """Test current estimation given resistance."""
    d = Disc(radius=0.1, angular_velocity=10.0)
    mf = MagneticField(field_strength=0.5, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    # V = 0.025, I = V / R = 0.025 / 10 = 0.0025
    current = v.get_current(resistance=10.0)
    expected_current = 0.025 / 10.0
    assert abs(current - expected_current) < 0.001


def test_voltage_calculation_zero_resistance():
    """Test current with zero resistance."""
    d = Disc(radius=0.1, angular_velocity=10.0)
    mf = MagneticField(field_strength=0.5, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    current = v.get_current(resistance=0.0)
    assert current == 0.0


def test_voltage_calculation_negative_resistance():
    """Test current with negative resistance."""
    d = Disc(radius=0.1, angular_velocity=10.0)
    mf = MagneticField(field_strength=0.5, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    current = v.get_current(resistance=-1.0)
    assert current == 0.0


def test_voltage_calculation_large_values():
    """Test voltage calculation with large values."""
    d = Disc(radius=1.0, angular_velocity=100.0)
    mf = MagneticField(field_strength=5.0, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    # V = 5 * 100 * 1² / 2 = 250
    expected_voltage = 5.0 * 100.0 * (1.0 ** 2) / 2.0
    assert abs(v.calculate_voltage() - expected_voltage) < 0.001


def test_voltage_calculation_small_values():
    """Test voltage calculation with small values."""
    d = Disc(radius=0.01, angular_velocity=0.1)
    mf = MagneticField(field_strength=0.01, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    # V = 0.01 * 0.1 * 0.01² / 2 = 0.01 * 0.1 * 0.0001 / 2 = 5e-7
    expected_voltage = 0.01 * 0.1 * (0.01 ** 2) / 2.0
    assert abs(v.calculate_voltage() - expected_voltage) < 1e-10


def test_voltage_calculation_update_disc():
    """Test voltage calculation after disc rotation update."""
    d = Disc(radius=0.1, angular_velocity=10.0)
    mf = MagneticField(field_strength=0.5, direction=1)
    v = VoltageCalculator(disc=d, magnetic_field=mf)
    
    # Initial voltage
    v1 = v.calculate_voltage()
    expected_v1 = 0.5 * 10.0 * (0.1 ** 2) / 2.0
    
    # Update disc (doesn't change angular_velocity, just angle)
    d.update(0.1)
    
    # Voltage should be the same
    v2 = v.calculate_voltage()
    expected_v2 = 0.5 * 10.0 * (0.1 ** 2) / 2.0
    
    assert abs(v1 - expected_v1) < 0.001
    assert abs(v2 - expected_v2) < 0.001
