
class FaultDetection:
    """Detects abnormal spacecraft conditions."""

    def check_power(self, battery_level):
        if battery_level <= 20:
            return "CRITICAL: Battery level. Safe mode required."

        if battery_level <= 40:
            return "WARNING: Battery level is low."

        return "POWER SYSTEM NORMAL"

    def check_temperature(self, temperature):
        if temperature >= 80:
            return "CRITICAL: High temperature detected."

        if temperature <= -20:
            return "WARNING: Low temperature detected."

        return "THERMAL SYSTEM NORMAL"

    def run_diagnostics(self, battery_level, temperature):
        return [
            self.check_power(battery_level),
            self.check_temperature(temperature),
        ]
