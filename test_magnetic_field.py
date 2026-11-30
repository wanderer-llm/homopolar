"""Tests for homopolar magnetic field."""

import pytest
from magnetic_field import MagneticField


def test_magnetic_field_creation():
    """Test magnetic field creation with default values."""
    mf = MagneticField()
    assert mf.field_strength == 0.5
    assert mf.direction == 1


def test_magnetic_field_custom_values():
    """Test magnetic field creation with custom values."""
    mf = MagneticField(field_strength=1.0, direction=-1)
    assert mf.field_strength == 1.0
    assert mf.direction == -1


def test_magnetic_field_get_magnitude():
    """Test magnitude retrieval."""
    mf = MagneticField(field_strength=0.5, direction=1)
    assert mf.get_magnitude() == 0.5
    
    mf = MagneticField(field_strength=-0.5, direction=-1)
    assert mf.get_magnitude() == 0.5


def test_magnetic_field_get_direction():
    """Test direction retrieval."""
    mf = MagneticField(direction=1)
    assert mf.get_direction() == 1
    
    mf = MagneticField(direction=-1)
    assert mf.get_direction() == -1


def test_magnetic_field_validate_valid():
    """Test validation with valid values."""
    mf = MagneticField(field_strength=0.5, direction=1)
    mf.validate()  # Should not raise
    
    mf = MagneticField(field_strength=1.0, direction=-1)
    mf.validate()  # Should not raise


def test_magnetic_field_validate_zero_strength():
    """Test validation with zero field strength."""
    mf = MagneticField(field_strength=0.0, direction=1)
    with pytest.raises(ValueError, match="positive"):
        mf.validate()


def test_magnetic_field_validate_negative_strength():
    """Test validation with negative field strength."""
    mf = MagneticField(field_strength=-0.5, direction=1)
    with pytest.raises(ValueError, match="positive"):
        mf.validate()


def test_magnetic_field_validate_direction_one():
    """Test validation with direction +1."""
    mf = MagneticField(field_strength=0.5, direction=1)
    mf.validate()  # Should not raise


def test_magnetic_field_validate_direction_minus_one():
    """Test validation with direction -1."""
    mf = MagneticField(field_strength=0.5, direction=-1)
    mf.validate()  # Should not raise


def test_magnetic_field_validate_invalid_direction():
    """Test validation with invalid direction."""
    mf = MagneticField(field_strength=0.5, direction=0)
    with pytest.raises(ValueError):
        mf.validate()


def test_magnetic_field_validate_invalid_direction_two():
    """Test validation with direction 2."""
    mf = MagneticField(field_strength=0.5, direction=2)
    with pytest.raises(ValueError):
        mf.validate()


def test_magnetic_field_weak_field():
    """Test magnetic field with weak strength."""
    mf = MagneticField(field_strength=0.01, direction=1)
    assert mf.get_magnitude() == 0.01


def test_magnetic_field_strong_field():
    """Test magnetic field with strong strength."""
    mf = MagneticField(field_strength=5.0, direction=-1)
    assert mf.get_magnitude() == 5.0
