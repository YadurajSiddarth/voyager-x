
import unittest

from voyager_x.power import PowerSubsystem


class TestPowerSubsystem(unittest.TestCase):

    def setUp(self):
        self.power = PowerSubsystem()

    def test_initial_battery(self):
        self.assertEqual(self.power.battery_level, 100.0)

    def test_consume_power(self):
        self.power.consume_power(25)
        self.assertEqual(self.power.battery_level, 75.0)

    def test_battery_cannot_go_negative(self):
        self.power.consume_power(150)
        self.assertEqual(self.power.battery_level, 0.0)

    def test_safe_mode_activates(self):
        self.power.consume_power(85)
        self.assertTrue(self.power.safe_mode)

    def test_recharge(self):
        self.power.consume_power(50)
        self.power.recharge(20)
        self.assertEqual(self.power.battery_level, 70.0)

    def test_negative_consumption_rejected(self):
        with self.assertRaises(ValueError):
            self.power.consume_power(-10)


if __name__ == "__main__":
    unittest.main()
