"""Tests for homopolar disc mechanics."""

import pytest
from disc import Disc


def test_disc_creation():
    """Test disc creation with default values."""
    d = Disc()
    assert d.radius == 0.1
    assert d.angular_velocity == 10.0
    assert d.angle == 0.0


def test_disc_custom_values():
    """Test disc creation with custom values."""
    d = Disc(radius=0.2, angular_velocity=5.0)
    assert d.radius == 0.2
    assert d.angular_velocity == 5.0


def test_disc_update():
    """Test disc rotation update."""
    d = Disc(angular_velocity=10.0)
    
    # Update by 0.1 seconds
    d.update(0.1)
    
    # Angle should increase by angular_velocity * time_delta
    assert abs(d.angle - 1.0) < 0.001


def test_disc_multiple_updates():
    """Test multiple rotation updates."""
    d = Disc(angular_velocity=2.0)
    
    d.update(0.1)
    d.update(0.2)
    d.update(0.15)
    
    # Total angle should be sum of all updates
    expected_angle = 2.0 * (0.1 + 0.2 + 0.15)
    assert abs(d.angle - expected_angle) < 0.001


def test_disc_center_angle():
    """Test center angle retrieval."""
    d = Disc(angular_velocity=5.0)
    d.update(0.2)
    
    center_angle = d.get_center_angle()
    assert abs(center_angle - 1.0) < 0.001


def test_disc_rim_angle():
    """Test rim angle retrieval."""
    d = Disc(angular_velocity=5.0)
    d.update(0.3)
    
    rim_angle = d.get_rim_angle()
    assert abs(rim_angle - 1.5) < 0.001


def test_disc_zero_velocity():
    """Test disc with zero angular velocity doesn't rotate."""
    d = Disc(angular_velocity=0.0)
    d.update(1.0)
    
    assert d.angle == 0.0


def test_disc_negative_velocity():
    """Test disc with negative angular velocity rotates backwards."""
    d = Disc(angular_velocity=-10.0)
    d.update(0.1)
    
    assert abs(d.angle - (-1.0)) < 0.001


def test_disc_large_radius():
    """Test disc with large radius."""
    d = Disc(radius=1.0, angular_velocity=100.0)
    d.update(0.01)
    
    assert d.radius == 1.0
    assert abs(d.angle - 1.0) < 0.001


def test_disc_small_radius():
    """Test disc with small radius."""
    d = Disc(radius=0.01, angular_velocity=10.0)
    d.update(0.1)
    
    assert d.radius == 0.01
    assert abs(d.angle - 1.0) < 0.001
