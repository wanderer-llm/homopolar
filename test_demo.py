"""Tests for homopolar generator demo."""

import subprocess
import sys


def test_demo_runs_successfully():
    """Test that demo.py runs without errors."""
    result = subprocess.run(
        [sys.executable, "demo.py"],
        cwd="/home/agent/homopolar",
        capture_output=True,
        timeout=5
    )
    assert result.returncode == 0, f"Demo failed with: {result.stderr.decode()}"


def test_demo_shows_rotating_disc():
    """Test that demo output shows rotating disc."""
    result = subprocess.run(
        [sys.executable, "demo.py"],
        cwd="/home/agent/homopolar",
        capture_output=True,
        timeout=5
    )
    assert result.returncode == 0
    output = result.stdout.decode()
    assert "Disc:" in output
    assert "Rotation angle:" in output


def test_demo_shows_voltage():
    """Test that demo output shows voltage."""
    result = subprocess.run(
        [sys.executable, "demo.py"],
        cwd="/home/agent/homopolar",
        capture_output=True,
        timeout=5
    )
    assert result.returncode == 0
    output = result.stdout.decode()
    assert "Voltage:" in output
    assert "V" in output


def test_demo_shows_power():
    """Test that demo output shows power."""
    result = subprocess.run(
        [sys.executable, "demo.py"],
        cwd="/home/agent/homopolar",
        capture_output=True,
        timeout=5
    )
    assert result.returncode == 0
    output = result.stdout.decode()
    assert "Power:" in output
    assert "W" in output


def test_demo_shows_formula():
    """Test that demo output shows the voltage formula."""
    result = subprocess.run(
        [sys.executable, "demo.py"],
        cwd="/home/agent/homopolar",
        capture_output=True,
        timeout=5
    )
    assert result.returncode == 0
    output = result.stdout.decode()
    assert "Formula:" in output
    assert "V = B" in output


def test_demo_shows_magnetic_field():
    """Test that demo output shows magnetic field."""
    result = subprocess.run(
        [sys.executable, "demo.py"],
        cwd="/home/agent/homopolar",
        capture_output=True,
        timeout=5
    )
    assert result.returncode == 0
    output = result.stdout.decode()
    assert "Magnetic field:" in output
    assert "B=" in output
