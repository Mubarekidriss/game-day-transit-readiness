import unittest
from event_model import required_flow


class EventTests(unittest.TestCase):
    def test_flow(self):
        self.assertEqual(required_flow(1200, 60), 20)
    def test_shorter_window(self):
        self.assertEqual(required_flow(1800, 30), 60)
    def test_zero_demand(self):
        self.assertEqual(required_flow(0, 60), 0)
    def test_surge_peak_window(self):
        self.assertEqual(required_flow(1200, 15), 80)
    def test_invalid_inputs(self):
        for args in [(-1, 60), (100, 0), (100, -2)]:
            with self.assertRaises(ValueError):
                required_flow(*args)


if __name__ == '__main__':
    unittest.main(verbosity=2)
