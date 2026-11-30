"""Homopolar generator voltage calculation."""

import math


class VoltageCalculator:
    """Calculate voltage and power output from homopolar generator."""
    
    def __init__(self, disc=None, magnetic_field=None):
        """Initialize voltage calculator with disc and magnetic field.
        
        Args:
            disc: Disc object representing the rotating disc
            magnetic_field: MagneticField object representing the static field
        """
        self.disc = disc
        self.magnetic_field = magnetic_field
    
    def calculate_voltage(self) -> float:
        """Calculate voltage generated between center and rim.
        
        Uses the homopolar generator formula:
        V = B * ω * r² / 2
        
        Where:
        - B is magnetic field strength (Tesla)
        - ω is angular velocity (rad/s)
        - r is disc radius (meters)
        
        Returns:
            Voltage in volts
        """
        if self.disc is None or self.magnetic_field is None:
            return 0.0
        
        B = self.magnetic_field.get_magnitude()
        omega = self.disc.angular_velocity
        r = self.disc.radius
        
        # V = B * ω * r² / 2
        voltage = B * omega * (r ** 2) / 2.0
        
        return voltage
    
    def get_power(self, current: float = None) -> float:
        """Calculate power output.
        
        Args:
            current: Current in amperes. If None, returns 0.
            
        Returns:
            Power in watts (P = V * I)
        """
        voltage = self.calculate_voltage()
        if current is None:
            return 0.0
        
        return voltage * current
    
    def get_current(self, resistance: float) -> float:
        """Estimate current given circuit resistance.
        
        Uses Ohm's law: I = V / R
        
        Args:
            resistance: Circuit resistance in ohms
            
        Returns:
            Current in amperes
        """
        voltage = self.calculate_voltage()
        if resistance <= 0:
            return 0.0
        
        return voltage / resistance
