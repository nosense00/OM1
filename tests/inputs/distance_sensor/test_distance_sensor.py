import unittest
from src.om1.inputs.distance_sensor.distance_sensor import DistanceSensor

class TestDistanceSensor(unittest.TestCase):
    def test_read_returns_float(self):
        sensor = DistanceSensor(pin=5)
        value = sensor.read()
        self.assertIsInstance(value, float)
        self.assertEqual(value, 0.0)

if __name__ == "__main__":
    unittest.main()
