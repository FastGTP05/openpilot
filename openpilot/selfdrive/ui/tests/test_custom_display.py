import unittest
from itertools import pairwise

from openpilot.selfdrive.ui.onroad.custom_display import lead_labels, path_hsl


class TestCustomDisplay(unittest.TestCase):
  def test_coast_is_yellow(self):
    for accel in (-0.15, 0, 0.15, float('nan')):
      self.assertEqual(path_hsl(accel), (1 / 6, 0.8, 0.6))

  def test_braking_and_acceleration_intensity(self):
    for direction in (-1, 1):
      colors = [path_hsl(direction * a) for a in (0, 0.5, 1, 2)]
      self.assertEqual(sorted(c[1] for c in colors), [c[1] for c in colors])
      self.assertEqual(sorted((c[2] for c in colors), reverse=True), [c[2] for c in colors])
      for a, b in pairwise(colors):
        self.assertGreater(direction * (b[0] - a[0]), 0)
    self.assertEqual(path_hsl(-2), (0, 1, 0.5))
    self.assertEqual(path_hsl(2), (1 / 3, 1, 0.5))
    self.assertEqual(path_hsl(10), path_hsl(2))
    self.assertEqual(path_hsl(-10), path_hsl(-2))

  def test_metric_lead(self):
    self.assertEqual(lead_labels(30, -5, 20, True), ('30 m', '54 km/h', '1.5 s gap'))

  def test_imperial_lead(self):
    self.assertEqual(lead_labels(30.48, 0, 20, False), ('100 ft', '45 mph', '1.5 s gap'))

  def test_stopped_and_negative_lead_speed(self):
    self.assertEqual(lead_labels(10, -2, 0, True), ('10 m', '0 km/h', '-- s gap'))

  def test_invalid_data(self):
    for values in ((-1, 0, 1), (1, 0, -1), (float('nan'), 0, 1), (1, float('inf'), 1), (1, 0, float('nan'))):
      self.assertIsNone(lead_labels(*values, metric=True))


if __name__ == '__main__':
  unittest.main()
