# Economy model

`forge/economy.json`, the input of `simulate.py`. Times are minutes of active play. Unknown fields are rejected, so typos surface.

```json
{
  "currencies": ["coins"],
  "start": {"coins": 0},
  "income_per_minute": {"coins": 30},
  "daily_reward": {"coins": 50},
  "items": [
    {"id": "bag", "cost": {"coins": 100}, "growth": 1.6, "max": 5,
     "add_per_minute": {"coins": 10}},
    {"id": "magnet", "cost": {"coins": 400}, "requires": ["bag"], "multiply_income": 1.5}
  ],
  "rebirth": {"after": "magnet", "income_bonus": 0.5, "max": 3},
  "players": [
    {"name": "casual", "count": 30, "minutes_per_session": 10, "sessions_per_day": 0.5, "days": 14, "efficiency": 0.6},
    {"name": "regular", "count": 40, "minutes_per_session": 20, "sessions_per_day": 1, "days": 14},
    {"name": "grinder", "count": 15, "minutes_per_session": 60, "sessions_per_day": 2, "days": 14},
    {"name": "paying", "count": 15, "minutes_per_session": 20, "sessions_per_day": 1, "days": 14, "paid_multiplier": 2}
  ],
  "targets": {
    "reach": [{"item": "bag", "min_minutes": 1, "max_minutes": 3, "players": ["regular"]}],
    "max_wait_minutes": 10,
    "max_surplus_ratio": 3,
    "min_content_minutes": 30
  }
}
```

| Field | Meaning |
|---|---|
| `growth` | price multiplier per level bought |
| `max` | how many times the item can be bought |
| `add_per_minute`, `multiply_income` | what the item does to income |
| `daily_reward` | given once on each day the player plays |
| `rebirth` | buying `after` resets items and balances and adds `income_bonus` to income |
| `min_content_minutes` | running out of things to buy is a problem only before this; without it, always |
| `count` | players of this profile; each differs by up to `spread` (default 0.3) |
| `efficiency` | share of the ideal income the player really earns |

Simulated players never save up for something while a cheaper thing is on sale, so
an expensive item next to cheap repeatable ones may show as `never bought`.

For random drops use the expected value: a 10% chance of 50 coins is 5 coins.
A thing that cannot be expressed here (trading, crafting chains, timers, limited
offers) is left out and named in the report.
