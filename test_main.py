
import unittest
from main import TrafficLight, DURATIONS, next_phase

class TestTrafficLight(unittest.TestCase):

    def test_red_to_red_yellow(self):
        self.assertEqual(
            next_phase(TrafficLight.RED),
            TrafficLight.RED_YELLOW
        )

    def test_red_yellow_to_green(self):
        self.assertEqual(
            next_phase(TrafficLight.RED_YELLOW),
            TrafficLight.GREEN
        )

    def test_green_to_yellow(self):
        self.assertEqual(
            next_phase(TrafficLight.GREEN),
            TrafficLight.YELLOW
        )

    def test_yellow_to_red(self):
        self.assertEqual(
            next_phase(TrafficLight.YELLOW),
            TrafficLight.RED
        )

    def test_positive_durations(self):
        for duration in DURATIONS.values():
            self.assertGreater(duration, 0)

    def test_full_cycle_duration(self):
        self.assertEqual(sum(DURATIONS.values()), 23)

if __name__ == "__main__":
    unittest.main()