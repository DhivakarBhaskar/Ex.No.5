import unittest

from smart_traffic_controller import recommend_signal


class TestSmartTrafficController(unittest.TestCase):
    def test_selects_approach_with_largest_queue(self):
        result = recommend_signal({"North": 12, "South": 25, "East": 8, "West": 16})
        self.assertEqual(result["selected_approach"], "South")
        self.assertEqual(result["vehicle_count"], 25)
        self.assertEqual(result["green_seconds"], 50)

    def test_equal_queues_follow_fixed_tie_order(self):
        result = recommend_signal({"North": 15, "South": 15, "East": 15, "West": 15})
        self.assertEqual(result["selected_approach"], "North")

    def test_zero_queues_return_minimum_duration(self):
        result = recommend_signal({"North": 0, "South": 0, "East": 0, "West": 0})
        self.assertEqual(result["selected_approach"], "North")
        self.assertEqual(result["green_seconds"], 10)

    def test_green_duration_is_capped_at_fifty_seconds(self):
        result = recommend_signal({"North": 100, "South": 0, "East": 0, "West": 0})
        self.assertEqual(result["green_seconds"], 50)

    def test_negative_count_is_rejected(self):
        with self.assertRaises(ValueError):
            recommend_signal({"North": -1, "South": 0, "East": 0, "West": 0})

    def test_count_above_one_hundred_is_rejected(self):
        with self.assertRaises(ValueError):
            recommend_signal({"North": 101, "South": 0, "East": 0, "West": 0})

    def test_decimal_count_is_rejected(self):
        with self.assertRaises(TypeError):
            recommend_signal({"North": 1.5, "South": 0, "East": 0, "West": 0})

    def test_missing_approach_is_rejected(self):
        with self.assertRaises(ValueError):
            recommend_signal({"North": 1, "South": 0, "East": 0})

    def test_unexpected_approach_is_rejected(self):
        with self.assertRaises(ValueError):
            recommend_signal({
                "North": 1, "South": 0, "East": 0, "West": 0, "Central": 3
            })

    def test_string_count_is_rejected(self):
        with self.assertRaises(TypeError):
            recommend_signal({"North": "12", "South": 0, "East": 0, "West": 0})


if __name__ == "__main__":
    unittest.main()
