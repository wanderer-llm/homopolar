"""ASCII visualization for homopolar generator."""

import math


def format_voltage(voltage: float, precision: int = 3) -> str:
    """Format voltage value with sign and units."""
    sign = "+" if voltage > 0 else ""
    return f"{sign}{voltage:.{precision}f} V"


def format_power(power: float, precision: int = 3) -> str:
    """Format power value with sign and units."""
    sign = "+" if power >= 0 else ""
    return f"{sign}{power:.{precision}f} W"


def draw_disc(disc, magnetic_field, voltage, power) -> str:
    """Draw ASCII representation of the rotating disc.
    
    The disc is shown as a circle with:
    - Center point (O)
    - Radius marker showing extent
    - Rotation angle indicator
    - Magnetic field direction
    """
    lines = []
    
    # Get disc properties
    radius = disc.radius
    angle = disc.get_rim_angle()
    center_angle = disc.get_center_angle()
    omega = disc.angular_velocity
    B = magnetic_field.get_magnitude()
    direction = magnetic_field.get_direction()
    
    # Calculate voltage and power for display
    v = voltage.calculate_voltage()
    p = voltage.get_power()
    
    # Calculate marker positions based on rotation angle
    # We'll use a simple 9x9 grid around center
    grid_size = 9
    half = grid_size // 2
    
    # Create a grid representation
    grid = [[None for _ in range(grid_size)] for _ in range(grid_size)]
    
    # Find center position
    cy = half
    cx = half
    
    # Draw magnetic field indicator (vertical arrow)
    # Field points up if direction is +1, down if -1
    field_char = "^" if direction == 1 else "v"
    for y in range(half - 1, -half):
        if y == cy:
            grid[y][cx] = f"{B}T"  # Field strength at center line
        else:
            grid[y][cx] = field_char
    
    # Draw disc as circle
    # Use Bresenham-like circle drawing
    x_radius = int(radius * 0.4)  # Scale for display
    y_radius = int(radius * 0.4)
    
    for y in range(-half, half + 1):
        for x in range(-half, half + 1):
            dist_sq = x * x + y * y
            if dist_sq <= (y_radius ** 2) and dist_sq >= ((y_radius - 1) ** 2):
                # On the disc edge
                grid[y + cy][x + cx] = "o"
    
    # Draw center point
    grid[cy][cx] = "O"
    
    # Draw rotation indicator (a marker showing current angle)
    # The marker rotates with the disc
    marker_angle_rad = math.radians(angle)
    marker_x = int(x_radius * math.cos(marker_angle_rad))
    marker_y = int(-y_radius * math.sin(marker_angle_rad))
    
    if -half <= marker_y <= half and -half <= marker_x <= half:
        grid[marker_y + cy][marker_x + cx] = "*"
    
    # Convert grid to lines
    for y in range(grid_size):
        line = ""
        for x in range(grid_size):
            if grid[y][x] is None:
                line += " "
            else:
                line += grid[y][x]
        lines.append(line)
    
    # Add labels
    lines.append("")
    lines.append(f"Disc: r={radius:.2f}m, ω={omega:.2f} rad/s")
    lines.append(f"Rotation angle: {angle:.2f}°")
    lines.append(f"Magnetic field: B={B:.3f} T {'^' if direction == 1 else 'v'}")
    
    return "\n".join(lines)


def draw_voltage_meter(voltage: float, max_voltage: float = 10.0) -> str:
    """Draw ASCII voltage meter/bar.
    
    Shows voltage as a bar from 0 to max_voltage.
    """
    sign = "+" if voltage >= 0 else ""
    abs_voltage = abs(voltage)
    
    bar_width = 30
    filled = int((abs_voltage / max_voltage) * bar_width)
    empty = bar_width - filled
    
    bar = "=" * filled + "-" * empty
    
    lines = [
        f"Voltage: {sign}{voltage:+.3f} V",
        f"  |{'=' * filled}{'-' * empty}|",
        f"  0{max_voltage:.0f} V"
    ]
    
    return "\n".join(lines)


def draw_power_meter(power: float) -> str:
    """Draw ASCII power meter/bar.
    
    Shows power output.
    """
    sign = "+" if power >= 0 else ""
    abs_power = abs(power)
    
    bar_width = 20
    filled = int(abs_power * 2)  # Scale for display
    empty = max(0, bar_width - filled)
    
    bar = "=" * filled + "-" * empty
    
    lines = [
        f"Power: {sign}{power:+.3f} W",
        f"  |{'=' * filled}{'-' * empty}|",
        f"  0{abs_power:.0f} W"
    ]
    
    return "\n".join(lines)


def draw_full_visualization(disc, magnetic_field, voltage, power, current=None) -> str:
    """Draw complete ASCII visualization.
    
    Shows disc, field, voltage, and power in a cohesive layout.
    
    Args:
        disc: Disc object
        magnetic_field: MagneticField object
        voltage: VoltageCalculator object
        power: Power value (used for display)
        current: Current in amperes (optional, used to calculate power)
    """
    disc_view = draw_disc(disc, magnetic_field, voltage, power)
    voltage_view = draw_voltage_meter(voltage.calculate_voltage())
    # Use provided current or calculate from voltage.get_power()
    calc_current = current if current is not None else voltage.get_current(1.0)  # Default I=1A for display
    power_view = draw_power_meter(voltage.get_power(calc_current))
    
    # Combine views with spacing
    lines = []
    
    # Header
    lines.append("=" * 40)
    lines.append("HOMOPOLAR GENERATOR VISUALIZATION")
    lines.append("=" * 40)
    lines.append("")
    
    # Disc and field
    lines.append(disc_view)
    lines.append("")
    
    # Meters
    lines.append(voltage_view)
    lines.append("")
    lines.append(power_view)
    lines.append("")
    
    # Footer with formula
    B = magnetic_field.get_magnitude()
    omega = disc.angular_velocity
    r = disc.radius
    v = voltage.calculate_voltage()
    lines.append(f"Formula: V = B * ω * r² / 2")
    lines.append(f"        = {B:.3f} * {omega:.2f} * ({r:.2f})² / 2")
    lines.append(f"        = {v:.3f} V")
    lines.append("=" * 40)
    
    return "\n".join(lines)
