
class PowerSubsystem:
    """Simulated spacecraft power management subsystem."""

    def __init__(self, battery_level=100.0):
        self.battery_level = battery_level
        self.safe_mode = False

    def consume_power(self, amount):
        """Consume battery power."""
        if amount < 0:
            raise ValueError("Power consumption cannot be negative.")

        self.battery_level = max(0.0, self.battery_level - amount)

        if self.battery_level <= 20.0:
            self.safe_mode = True

        return self.battery_level

    def recharge(self, amount):
        """Recharge battery without exceeding 100%."""
        if amount < 0:
            raise ValueError("Recharge amount cannot be negative.")

        self.battery_level = min(100.0, self.battery_level + amount)

        if self.battery_level > 20.0:
            self.safe_mode = False

        return self.battery_level

    def get_status(self):
        return {
            "battery_level": round(self.battery_level, 2),
            "safe_mode": self.safe_mode,
            "power_status": (
                "CRITICAL"
                if self.battery_level <= 20.0
                else "LOW"
                if self.battery_level <= 40.0
                else "NORMAL"
            ),
        }
