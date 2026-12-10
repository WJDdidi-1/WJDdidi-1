"""Verify a synthetic model of the DualSense fusion decision logic."""
import math
import unittest


def fuse(wifi, radar):
    """Return (rate in BPM, Wi-Fi weight) for two (rate, confidence) pairs."""
    wifi_rate, wifi_confidence = wifi
    radar_rate, radar_confidence = radar
    if wifi_rate is None and radar_rate is None:
        return None, None
    if wifi_rate is None:
        return radar_rate, 0.0
    if radar_rate is None:
        return wifi_rate, 1.0
    wifi_confidence = max(1e-6, wifi_confidence)
    radar_confidence = max(1e-6, radar_confidence)
    weight = min(0.95, max(0.05, wifi_confidence / (wifi_confidence + radar_confidence)))
    return weight * wifi_rate + (1 - weight) * radar_rate, weight


class FusionRegression(unittest.TestCase):
    def check_case(self, wifi, radar, expected_rate, expected_weight):
        rate, weight = fuse(wifi, radar)
        self.assertTrue(math.isclose(rate, expected_rate, abs_tol=1e-9))
        self.assertTrue(math.isclose(weight, expected_weight, abs_tol=1e-9))

    def test_equal_confidence(self):
        self.check_case((14, 1), (16, 1), 15, 0.5)

    def test_unequal_confidence(self):
        self.check_case((14, 3), (18, 1), 15, 0.75)

    def test_extreme_confidence_is_clamped(self):
        self.check_case((14, 100), (18, 1), 14.2, 0.95)
        self.check_case((14, 1), (18, 100), 17.8, 0.05)

    def test_missing_wifi(self):
        self.check_case((None, 0), (16, 1), 16, 0)

    def test_missing_radar(self):
        self.check_case((14, 1), (None, 0), 14, 1)

    def test_both_missing(self):
        self.assertEqual(fuse((None, 0), (None, 0)), (None, None))

    def test_zero_confidence_stays_finite(self):
        self.check_case((14, 0), (16, 0), 15, 0.5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
