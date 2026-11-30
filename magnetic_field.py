"""Homopolar generator magnetic field."""


class MagneticField:
    """A static magnetic field perpendicular to the rotating disc.
    
    The magnetic field causes Lorentz force on moving charge carriers
    in the rotating disc, generating voltage between center and rim.
    """
    
    def __init__(self, field_strength: float = 0.5, direction: int = 1):
        """Initialize magnetic field with strength (Tesla) and direction.
        
        Args:
            field_strength: Magnetic field strength in Tesla (must be positive)
            direction: Field direction (+1 for upward, -1 for downward)
        """
        self.field_strength = field_strength
        self.direction = direction
    
    def get_magnitude(self) -> float:
        """Return absolute magnetic field strength."""
        return abs(self.field_strength)
    
    def get_direction(self) -> int:
        """Return field direction (+1 or -1)."""
        return self.direction
    
    def validate(self):
        """Validate magnetic field properties.
        
        Raises:
            ValueError: If field_strength is not positive or direction is not ±1
        """
        if self.field_strength <= 0:
            raise ValueError("Magnetic field strength must be positive")
        if self.direction not in (1, -1):
            raise ValueError("Magnetic field direction must be +1 or -1")
