"""Homopolar generator disc mechanics."""

import math


class Disc:
    """A conductive disc rotating in a magnetic field."""
    
    def __init__(self, radius: float = 0.1, angular_velocity: float = 10.0):
        """Initialize disc with radius (meters) and angular velocity (rad/s).
        
        Args:
            radius: Radius of the disc in meters
            angular_velocity: Angular velocity in radians per second
        """
        self.radius = radius
        self.angular_velocity = angular_velocity
        self.angle = 0.0  # Current rotation angle in radians
    
    def update(self, time_delta: float):
        """Advance disc rotation by time_delta seconds.
        
        Args:
            time_delta: Time interval in seconds
        """
        self.angle += self.angular_velocity * time_delta
    
    def get_center_angle(self) -> float:
        """Return current angle at the center of the disc.
        
        For a rigid disc, this is just the current rotation angle.
        """
        return self.angle
    
    def get_rim_angle(self) -> float:
        """Return current angle at the rim of the disc.
        
        For a rigid disc, this is the same as the center angle.
        """
        return self.angle
