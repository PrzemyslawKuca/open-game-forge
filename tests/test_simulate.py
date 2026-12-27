import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from xml.dom.minidom import parseString

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "plugins/forge/skills/economy"))
import simulate  # noqa: E402


def model(**changes):
    base = {
        "currencies": ["coins"],
        "income_per_minute": {"coins": 10},
        "items": [{"id": "bag", "cost": {"coins": 20}}],
        "players": [{"name": "regular", "minutes_per_session": 10, "sessions_per_day": 1, "days": 1}],
    }
    base.update(changes)
    return base


def upgrades(cost, growth, count=30):
    return [{"id": "tool", "cost": {"coins": cost}, "growth": growth, "max": count,
             "add_per_minute": {"coins": 5}}]


def problems(data):
    return {finding["problem"] for finding in simulate.run(data)[1]}


class SimulateTest(unittest.TestCase):
    def test_time_to_first_purchase_matches_hand_calculation(self):
        results, _ = simulate.run(model())
        self.assertAlmostEqual(results[0]["bought"]["bag"]["minutes"], 2.0, places=3)

    def test_growth_raises_the_price_of_each_level(self):
        data = model(items=[{"id": "bag", "cost": {"coins": 10}, "growth": 2, "max": 3}])
        results, _ = simulate.run(data)
        # 10 + 20 + 40 coins at 10 a minute
        self.assertAlmostEqual(results[0]["everything_bought_at_minutes"], 7.0, places=3)

    def test_too_generous_economy_is_flagged(self):
        self.assertIn("runs out of things to buy", problems(model()))

    def test_too_stingy_economy_is_flagged(self):
        data = model(items=[{"id": "bag", "cost": {"coins": 1000}}],
                     targets={"max_wait_minutes": 5, "reach": [{"item": "bag", "max_minutes": 5}]})
        self.assertEqual({"never reached", "too few resources"}, problems(data))

    def test_healthy_economy_raises_nothing(self):
        data = model(items=upgrades(20, 1.15, 200),
                     targets={"max_wait_minutes": 8,
                              "reach": [{"item": "tool", "min_minutes": 1, "max_minutes": 3}]})
        self.assertEqual(set(), problems(data))

    def test_currency_without_a_source_is_a_blocker(self):
        data = model(currencies=["coins", "gems"], items=[{"id": "crown", "cost": {"gems": 1}}])
        self.assertIn("blocker: cannot ever afford", problems(data))

    def test_unused_currency_is_too_many_resources(self):
        data = model(currencies=["coins", "shells"], income_per_minute={"coins": 10, "shells": 10},
                     items=upgrades(20, 1.15, 200))
        self.assertIn("too many resources", problems(data))

    def test_sessions_spread_over_days(self):
        data = model(items=[{"id": "bag", "cost": {"coins": 250}}],
                     players=[{"name": "casual", "minutes_per_session": 10, "sessions_per_day": 1, "days": 5}])
        results, _ = simulate.run(data)
        self.assertEqual(results[0]["bought"]["bag"]["day"], 3)

    def test_daily_reward_alone_can_pay(self):
        data = model(income_per_minute={}, daily_reward={"coins": 10},
                     players=[{"name": "casual", "minutes_per_session": 5, "sessions_per_day": 1, "days": 3}])
        results, _ = simulate.run(data)
        self.assertEqual(results[0]["bought"]["bag"]["day"], 2)

    def test_days_without_a_session_earn_no_daily_reward(self):
        data = model(income_per_minute={}, daily_reward={"coins": 10},
                     players=[{"name": "casual", "minutes_per_session": 5, "sessions_per_day": 0.5, "days": 4}])
        results, _ = simulate.run(data)
        self.assertEqual(results[0]["bought"]["bag"]["day"], 3)

    def test_rebirth_resets_and_speeds_up(self):
        data = model(items=[{"id": "bag", "cost": {"coins": 20}}],
                     rebirth={"after": "bag", "income_bonus": 1, "max": 1})
        results, _ = simulate.run(data)
        # 2 min, reset, then 1 min at double income
        self.assertEqual(results[0]["rebirths"], 1)
        self.assertAlmostEqual(results[0]["everything_bought_at_minutes"], 3.0, places=3)

    def test_endless_cheap_upgrades_still_end(self):
        data = model(items=[{"id": "bag", "cost": {"coins": 0.001}, "max": 10**9}])
        results, _ = simulate.run(data)
        self.assertTrue(results[0]["capped"])

    def test_invalid_models_are_rejected(self):
        for bad in (model(items=[]), model(currencies=[]),
                    model(items=[{"id": "bag", "cost": {"coins": 0}}]),
                    model(items=[{"id": "bag", "cost": {"gold": 1}}]),
                    model(items=[{"id": "bag", "cost": {"coins": 1}, "growth": 0.5}]),
                    model(players=[{"name": "x", "minutes_per_session": 0, "sessions_per_day": 1, "days": 1}])):
            with self.assertRaises(simulate.ModelError):
                simulate.run(bad)

    def test_a_crowd_is_varied_but_repeatable(self):
        data = model(players=[{"name": "regular", "count": 100, "minutes_per_session": 10,
                               "sessions_per_day": 1, "days": 1}])
        first, second = simulate.run(data)[0], simulate.run(data)[0]
        times = [r["bought"]["bag"]["minutes"] for r in first]
        self.assertEqual(times, [r["bought"]["bag"]["minutes"] for r in second])
        self.assertEqual(len(times), 100)
        self.assertGreater(max(times), min(times))

    def test_findings_report_the_share_of_players(self):
        data = model(players=[{"name": "regular", "count": 50, "minutes_per_session": 10,
                               "sessions_per_day": 1, "days": 1}],
                     targets={"reach": [{"item": "bag", "max_minutes": 2}]})
        slow = [f for f in simulate.run(data)[1] if f["problem"] == "too slow"]
        self.assertEqual(len(slow), 1)
        self.assertTrue(0.2 < slow[0]["share_of_players"] < 0.8)

    def test_summary_does_not_grow_with_the_crowd(self):
        def size(count):
            data = model(players=[{"name": "regular", "count": count, "minutes_per_session": 10,
                                   "sessions_per_day": 1, "days": 1}])
            results = simulate.run(data)[0]
            return len(json.dumps(simulate.summarise(simulate.load(data), results)))

        self.assertLess(abs(size(500) - size(10)), 100)

    def test_runaway_growth_is_an_error_not_a_crash(self):
        data = model(items=[{"id": "bag", "cost": {"coins": 1}, "max": 5000, "multiply_income": 2}])
        with self.assertRaises(simulate.ModelError):
            simulate.run(data)

    def test_one_unreachable_item_is_a_blocker_even_beside_others(self):
        data = model(currencies=["coins", "gems"],
                     items=upgrades(20, 1.15, 500) + [{"id": "crown", "cost": {"gems": 1}}])
        self.assertIn("blocker: cannot ever afford", problems(data))

    def test_saving_daily_rewards_is_not_a_blocker(self):
        data = model(income_per_minute={}, daily_reward={"coins": 1})
        self.assertNotIn("blocker: cannot ever afford", problems(data))

    def test_typos_cycles_and_duplicates_are_rejected(self):
        player = {"name": "x", "minutes_per_session": 1, "sessions_per_day": 1, "days": 1}
        for bad in (model(items=[{"id": "bag", "cost": {"coins": 1}, "add_per_min": {}}]),
                    model(players=[player, player]),
                    model(targets={"reach": [{"item": "bag", "players": ["Regular"]}]}),
                    model(items=[{"id": "a", "cost": {"coins": 1}, "requires": ["b"]},
                                 {"id": "b", "cost": {"coins": 1}, "requires": ["a"]}])):
            with self.assertRaises(simulate.ModelError):
                simulate.run(bad)

    def test_the_documented_example_has_no_early_purchase(self):
        text = (Path(simulate.__file__).parent / "model.md").read_text(encoding="utf-8")
        example = json.loads(text.split("```json")[1].split("```")[0])
        self.assertNotIn("too fast", problems(example))

    def test_command_line_writes_valid_chart(self):
        with tempfile.TemporaryDirectory() as folder:
            path, svg = os.path.join(folder, "m.json"), os.path.join(folder, "c.svg")
            Path(path).write_text(json.dumps(model()), encoding="utf-8")
            with open(os.devnull, "w") as quiet:
                stdout, sys.stdout = sys.stdout, quiet
                try:
                    self.assertEqual(simulate.main([path, "--svg", svg]), 0)
                finally:
                    sys.stdout = stdout
            parseString(Path(svg).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
