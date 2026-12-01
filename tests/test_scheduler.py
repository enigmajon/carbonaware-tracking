import unittest

from src.scheduler import plan


def make(vals):
    return [(f"slot{i}", v) for i, v in enumerate(vals)]


class PlanTests(unittest.TestCase):
    def test_finds_clean_window(self):
        # 4 h job = 8 slots. Clean block of 8 slots starts at index 10.
        vals = [300] * 10 + [100] * 8 + [300] * 30
        r = plan(make(vals), job_hours=4, max_delay_hours=12)
        self.assertEqual(r["best_start"], "slot10")
        self.assertEqual(r["delay_h"], 5.0)
        self.assertAlmostEqual(r["best_avg"], 100)
        self.assertAlmostEqual(r["now_avg"], 300)

    def test_respects_max_delay(self):
        vals = [300] * 40 + [100] * 8
        r = plan(make(vals), job_hours=4, max_delay_hours=2)   # may start only in the first 5 slots
        self.assertLessEqual(r["delay_h"], 2)
        self.assertAlmostEqual(r["best_avg"], 300)

    def test_now_is_best(self):
        vals = [100] * 8 + [300] * 40
        r = plan(make(vals), job_hours=4, max_delay_hours=12)
        self.assertEqual(r["delay_h"], 0)
        self.assertAlmostEqual(r["best_avg"], r["now_avg"])

    def test_saving_never_negative(self):
        vals = [250, 240, 230, 220, 210, 200, 190, 180, 170, 160, 150, 140, 130, 120, 110, 100] * 3
        r = plan(make(vals), job_hours=2, max_delay_hours=6)
        self.assertLessEqual(r["best_avg"], r["now_avg"])

    def test_too_little_data(self):
        with self.assertRaises(ValueError):
            plan(make([100] * 3), job_hours=4, max_delay_hours=12)


if __name__ == "__main__":
    unittest.main()
