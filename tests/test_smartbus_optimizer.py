import unittest

from smartbus_optimizer import analyse_route


class TestSmartBusOptimizer(unittest.TestCase):
    def test_low_demand_returns_normal_monitoring(self):
        result = analyse_route("R01", 2, 5, 50)
        self.assertEqual(result["recommendation"], "NORMAL_MONITORING")
        self.assertEqual(result["priority_score"], 8.0)

    def test_high_occupancy_triggers_officer_review(self):
        result = analyse_route("R02", 0, 45, 50)
        self.assertEqual(result["recommendation"], "OFFICER_REVIEW")

    def test_high_waiting_count_is_capped_at_full_pressure(self):
        result = analyse_route("R03", 80, 10, 50)
        self.assertEqual(result["waiting_pressure"], 100.0)
        self.assertEqual(result["recommendation"], "OFFICER_REVIEW")

    def test_exact_threshold_triggers_officer_review(self):
        # 100% occupancy contributes 60; 10 waiting passengers
        # contribute 10, giving an exact priority score of 70.
        result = analyse_route("R04", 10, 50, 50)
        self.assertEqual(result["priority_score"], 70.0)
        self.assertEqual(result["recommendation"], "OFFICER_REVIEW")

    def test_blank_route_id_is_rejected(self):
        with self.assertRaises(ValueError):
            analyse_route("  ", 0, 0, 50)

    def test_negative_waiting_count_is_rejected(self):
        with self.assertRaises(ValueError):
            analyse_route("R05", -1, 0, 50)

    def test_occupancy_above_capacity_is_rejected(self):
        with self.assertRaises(ValueError):
            analyse_route("R06", 1, 51, 50)

    def test_zero_capacity_is_rejected(self):
        with self.assertRaises(ValueError):
            analyse_route("R07", 1, 0, 0)

    def test_decimal_or_text_count_is_rejected(self):
        with self.assertRaises(TypeError):
            analyse_route("R08", 2.5, 0, 50)
        with self.assertRaises(TypeError):
            analyse_route("R08", "two", 0, 50)

    def test_negative_occupancy_is_rejected(self):
        with self.assertRaises(ValueError):
            analyse_route("R09", 1, -1, 50)


if __name__ == "__main__":
    unittest.main()
