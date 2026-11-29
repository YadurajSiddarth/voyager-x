
import unittest

from voyager_x.fault_detection import FaultDetection


class TestFaultDetection(unittest.TestCase):

    def setUp(self):
        self.detector = FaultDetection()

    def test_normal_power(self):
        self.assertEqual(
            self.detector.check_power(80),
            "POWER SYSTEM NORMAL"
        )

    def test_low_power_warning(self):
        self.assertEqual(
            self.detector.check_power(30),
            "WARNING: Battery level is low."
        )

    def test_critical_power(self):
        self.assertEqual(
            self.detector.check_power(10),
            "CRITICAL: Battery level. Safe mode required."
        )

    def test_high_temperature(self):
        self.assertEqual(
            self.detector.check_temperature(85),
            "CRITICAL: High temperature detected."
        )

    def test_normal_temperature(self):
        self.assertEqual(
            self.detector.check_temperature(25),
            "THERMAL SYSTEM NORMAL"
        )


if __name__ == "__main__":
    unittest.main()
