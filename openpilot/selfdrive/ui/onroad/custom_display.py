"""4OP display calculations, independent of the driving controllers."""
import math


def path_hsl(acceleration: float) -> tuple[float, float, float]:
  """Yellow coast deadband, progressively stronger red/green through +/-2 m/s²."""
  if not math.isfinite(acceleration):
    acceleration = 0.0
  intensity = min(max((abs(acceleration) - 0.15) / 1.85, 0.0), 1.0)
  hue = 60 + math.copysign(60 * intensity, acceleration)
  return hue / 360, 0.8 + 0.2 * intensity, 0.6 - 0.1 * intensity


def lead_labels(distance: float, relative_speed: float, ego_speed: float, metric: bool) -> tuple[str, str, str] | None:
  if not all(math.isfinite(v) for v in (distance, relative_speed, ego_speed)) or distance < 0 or ego_speed < 0:
    return None
  distance_label = f"{distance if metric else distance / 0.3048:.0f} {'m' if metric else 'ft'}"
  speed = max(0.0, ego_speed + relative_speed) * (3.6 if metric else 2.2369362921)
  speed_label = f"{speed:.0f} {'km/h' if metric else 'mph'}"
  # Time headway, not time to collision. Undefined when the ego car is stopped.
  gap_label = f"{distance / ego_speed:.1f} s gap" if ego_speed > 0.5 else "-- s gap"
  return distance_label, speed_label, gap_label
