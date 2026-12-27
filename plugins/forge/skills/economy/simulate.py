#!/usr/bin/env python3
"""Simulate players in a game economy described as JSON. Standard library only.

Usage: simulate.py MODEL.json [--svg CHART.svg]

Each simulated player earns currencies every second and always buys the
affordable item that pays for itself soonest, or the cheapest one when nothing
changes income. That is a simplification: results are a guide, not a forecast.
The format is described in model.md next to this file.
"""

import argparse
import json
import math
import os
import random
import sys
from html import escape

MAX_PLAY_SECONDS = 500 * 3600  # per player
MAX_STEPS = 200_000  # per player, so a runaway model always ends
MAX_PLAYERS = 2_000


class ModelError(ValueError):
    pass


def _number(value, where, minimum=0.0, strict=False):
    ok = isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)
    if not ok or value < minimum or (strict and value == minimum):
        word = "greater than" if strict else "at least"
        raise ModelError(f"{where} must be a number {word} {minimum:g}")
    return float(value)


def _amounts(value, where, currencies, positive=False):
    if not isinstance(value, dict):
        raise ModelError(f"{where} must be an object such as {{\"coins\": 10}}")
    out = {}
    for name, amount in value.items():
        if name not in currencies:
            raise ModelError(f"{where}: unknown currency '{name}'")
        out[name] = _number(amount, f"{where}.{name}", strict=positive)
    return out


def _known(raw, where, keys):
    if not isinstance(raw, dict):
        raise ModelError(f"{where} must be an object")
    unknown = sorted(set(raw) - set(keys.split()))
    if unknown:
        raise ModelError(f"{where}: unknown field '{unknown[0]}'")


def _reject_cycles(items):
    requires = {item["id"]: item["requires"] for item in items}
    done = set()

    def visit(ident, path):
        if ident in path:
            raise ModelError(f"items require each other: {ident}")
        if ident not in done:
            for needed in requires[ident]:
                visit(needed, path | {ident})
            done.add(ident)

    for ident in requires:
        visit(ident, frozenset())


def load(data):
    """Validate a model and return it with defaults filled in."""
    if not isinstance(data, dict):
        raise ModelError("the model must be a JSON object")
    _known(data, "model", "currencies start income_per_minute daily_reward items rebirth players targets")
    currencies = data.get("currencies")
    if not isinstance(currencies, list) or not currencies:
        raise ModelError("'currencies' must be a non-empty list")

    items, ids = [], set()
    for raw in data.get("items", []):
        _known(raw, "item", "id cost growth max requires add_per_minute multiply_income")
        ident = raw.get("id")
        if not isinstance(ident, str) or not ident or ident in ids:
            raise ModelError("every item needs a unique text 'id'")
        ids.add(ident)
        cost = _amounts(raw.get("cost"), f"{ident}.cost", currencies, positive=True)
        if not cost:
            raise ModelError(f"{ident}.cost must not be empty")
        items.append({
            "id": ident,
            "cost": cost,
            "growth": _number(raw.get("growth", 1), f"{ident}.growth", 1),
            "max": int(_number(raw.get("max", 1), f"{ident}.max", 1)),
            "requires": raw.get("requires", []),
            "add": _amounts(raw.get("add_per_minute", {}), f"{ident}.add_per_minute", currencies),
            "multiply": _number(raw.get("multiply_income", 1), f"{ident}.multiply_income", 0, True),
        })
    if not items:
        raise ModelError("'items' must not be empty")
    for item in items:
        unknown = [r for r in item["requires"] if r not in ids]
        if unknown:
            raise ModelError(f"{item['id']}.requires: unknown item '{unknown[0]}'")
    _reject_cycles(items)

    players = []
    for raw in data.get("players", []):
        _known(raw, "player", "name count spread minutes_per_session sessions_per_day days efficiency paid_multiplier")
        name = raw.get("name")
        if not isinstance(name, str) or not name or any(p["name"] == name for p in players):
            raise ModelError("every player profile needs a unique 'name'")
        players.append({
            "name": name,
            "minutes": _number(raw.get("minutes_per_session"), f"{name}.minutes_per_session", 0, True),
            "sessions": _number(raw.get("sessions_per_day"), f"{name}.sessions_per_day", 0, True),
            "days": int(_number(raw.get("days"), f"{name}.days", 1)),
            "efficiency": _number(raw.get("efficiency", 1), f"{name}.efficiency", 0, True),
            "multiplier": _number(raw.get("paid_multiplier", 1), f"{name}.paid_multiplier", 0, True),
            "count": int(_number(raw.get("count", 1), f"{name}.count", 1)),
            "spread": _number(raw.get("spread", 0.3), f"{name}.spread", 0),
        })
    if not players:
        raise ModelError("'players' must not be empty")
    if sum(p["count"] for p in players) > MAX_PLAYERS:
        raise ModelError(f"at most {MAX_PLAYERS} players in one run")
    if any(p["spread"] >= 1 for p in players):
        raise ModelError("'spread' must be below 1")

    rebirth = data.get("rebirth")
    if rebirth is not None:
        _known(rebirth, "rebirth", "after income_bonus max")
        if rebirth.get("after") not in ids:
            raise ModelError("rebirth.after must name an item")
        rebirth = {
            "after": rebirth["after"],
            "bonus": _number(rebirth.get("income_bonus"), "rebirth.income_bonus", 0),
            "max": int(_number(rebirth.get("max", 1), "rebirth.max", 1)),
        }

    targets = data.get("targets", {})
    _known(targets, "targets", "reach max_wait_minutes max_surplus_ratio min_content_minutes")
    reach = targets.get("reach", [])
    names = {p["name"] for p in players}
    for target in reach:
        _known(target, "targets.reach", "item min_minutes max_minutes players")
        if target.get("item") not in ids:
            raise ModelError("targets.reach: every entry needs an existing 'item'")
        if not set(target.get("players", [])) <= names:
            raise ModelError("targets.reach: 'players' names a profile that does not exist")
    return {
        "currencies": currencies,
        "start": _amounts(data.get("start", {}), "start", currencies),
        "income": _amounts(data.get("income_per_minute", {}), "income_per_minute", currencies),
        "daily": _amounts(data.get("daily_reward", {}), "daily_reward", currencies),
        "items": items,
        "players": players,
        "rebirth": rebirth,
        "reach": reach,
        "max_wait": targets.get("max_wait_minutes"),
        "max_surplus": targets.get("max_surplus_ratio", 3),
        "min_content": targets.get("min_content_minutes"),
    }


def simulate_player(model, player):
    balance = {c: model["start"].get(c, 0.0) for c in model["currencies"]}
    owned = {item["id"]: 0 for item in model["items"]}
    first_bought = {}
    rebirths = 0
    day = 1
    session_length = player["minutes"] * 60
    sessions_per_day = player["sessions"]
    played = last_purchase = longest_wait = 0.0
    in_session = session_length
    sessions_today = 0.0
    timeline = [(0.0, 0)]
    purchases = steps = 0
    capped = False

    def rates():
        add = dict(model["income"])
        factor = player["efficiency"] * player["multiplier"]
        if model["rebirth"]:
            factor *= 1 + model["rebirth"]["bonus"] * rebirths
        for item in model["items"]:
            count = owned[item["id"]]
            if count:
                for c, amount in item["add"].items():
                    add[c] = add.get(c, 0) + amount * count
                factor *= item["multiply"] ** count
        return {c: add.get(c, 0) * factor / 60 for c in model["currencies"]}, factor

    def price(item):
        return {c: a * item["growth"] ** owned[item["id"]] for c, a in item["cost"].items()}

    def available():
        return [i for i in model["items"]
                if owned[i["id"]] < i["max"] and all(owned[r] for r in i["requires"])]

    def wait_for(cost, income):
        """Seconds of play until the cost is covered; inf if it never is."""
        longest = 0.0
        for c, amount in cost.items():
            missing = amount - balance[c]
            if missing > 1e-9:
                if income[c] <= 0 and model["daily"].get(c, 0) <= 0:
                    return math.inf
                longest = max(longest, missing / income[c] if income[c] > 0 else math.inf)
        return longest

    def value(item, income, factor):
        """Lower is better: minutes of income the item costs per unit it returns."""
        cost = sum(price(item).values())
        total = sum(income.values()) * 60
        gain = sum(item["add"].values()) * factor * item["multiply"] + total * (item["multiply"] - 1)
        return (0, cost / gain) if gain > 0 else (1, cost)

    rewarded_day = 0

    while day <= player["days"]:
        if day != rewarded_day:  # only days with a session earn the daily reward
            rewarded_day = day
            for c, amount in model["daily"].items():
                balance[c] += amount
        steps += 1
        if steps > MAX_STEPS or played >= MAX_PLAY_SECONDS:
            capped = True
            break
        income, factor = rates()
        candidates = available()
        affordable = [i for i in candidates if wait_for(price(i), income) == 0]
        if affordable:
            item = min(affordable, key=lambda i: value(i, income, factor))
            for c, amount in price(item).items():
                balance[c] -= amount
            owned[item["id"]] += 1
            purchases += 1
            longest_wait = max(longest_wait, played - last_purchase)
            last_purchase = played
            first_bought.setdefault(item["id"], {"minutes": played / 60, "day": day})
            timeline.append((played / 60, purchases))
            rebirth = model["rebirth"]
            if rebirth and item["id"] == rebirth["after"] and rebirths < rebirth["max"]:
                rebirths += 1
                owned = {key: 0 for key in owned}
                balance = {c: model["start"].get(c, 0.0) for c in model["currencies"]}
            continue

        if not candidates:
            step = in_session
        else:
            step = min(min(wait_for(price(i), income) for i in candidates), in_session)
        step = max(step, 1e-6) if math.isfinite(step) else in_session
        for c in model["currencies"]:
            balance[c] += income[c] * step
        played += step
        in_session -= step
        if in_session <= 1e-9:
            in_session = session_length
            sessions_today += 1
            while sessions_today >= sessions_per_day - 1e-9:
                sessions_today -= sessions_per_day
                day += 1

    left = [i for i in model["items"] if owned[i["id"]] < i["max"]]
    sources = {c for c in model["currencies"]
               if model["income"].get(c, 0) > 0 or model["daily"].get(c, 0) > 0
               or any(i["add"].get(c, 0) > 0 for i in model["items"])}
    stuck = []
    for _ in model["items"]:  # items behind a stuck item are stuck too
        for i in left:
            no_source = any(c not in sources and balance[c] < a for c, a in price(i).items())
            if i["id"] not in stuck and not owned[i["id"]] and (no_source or set(i["requires"]) & set(stuck)):
                stuck.append(i["id"])
    if left:
        longest_wait = max(longest_wait, played - last_purchase)
    surplus = {}
    for c in model["currencies"]:
        costs = [price(i)[c] for i in left if c in i["cost"]]
        if costs:
            surplus[c] = balance[c] / min(costs)
        else:
            surplus[c] = None if balance[c] <= 0 else math.inf
    return {
        "name": player["name"],
        "played_hours": played / 3600,
        "purchases": purchases,
        "rebirths": rebirths,
        "bought": first_bought,
        "longest_wait_minutes": longest_wait / 60,
        "everything_bought_at_minutes": None if left else last_purchase / 60,
        "balance": {c: round(v, 2) for c, v in balance.items()},
        "surplus_ratio": surplus,
        "stuck": stuck,
        "capped": capped,
        "timeline": timeline,
    }


def population(model):
    """Turn each profile into its players. The same model gives the same players."""
    crowd = []
    for profile in model["players"]:
        rng = random.Random(profile["name"])
        for _ in range(profile["count"]):
            player = dict(profile)
            if profile["count"] > 1:
                for key in ("minutes", "sessions", "efficiency"):
                    player[key] *= 1 + rng.uniform(-profile["spread"], profile["spread"])
                if profile["efficiency"] <= 1:  # nobody beats the ideal income
                    player["efficiency"] = min(player["efficiency"], 1.0)
            crowd.append(player)
    return crowd


def _player_findings(model, r):
    """(problem, subject, measured value or None) for one player."""
    for target in model["reach"]:
        if target.get("players") and r["name"] not in target["players"]:
            continue
        ident, got = target["item"], r["bought"].get(target["item"])
        if not got:
            yield "never reached", ident, None
        elif "max_minutes" in target and got["minutes"] > target["max_minutes"]:
            yield "too slow", f"{ident} (at most {target['max_minutes']} min)", got["minutes"]
        elif "min_minutes" in target and got["minutes"] < target["min_minutes"]:
            yield "too fast", f"{ident} (at least {target['min_minutes']} min)", got["minutes"]
    if model["max_wait"] is not None and r["longest_wait_minutes"] > model["max_wait"]:
        yield "too few resources", f"minutes without a purchase (at most {model['max_wait']})", r["longest_wait_minutes"]
    done_at = r["everything_bought_at_minutes"]
    if done_at is not None:
        if model["min_content"] is None or done_at < model["min_content"]:
            yield "runs out of things to buy", "minutes until everything is bought", done_at
    else:
        for c, ratio in r["surplus_ratio"].items():
            if ratio is not None and ratio > model["max_surplus"]:
                yield "too many resources", f"{c}: stock compared with the next price", None if math.isinf(ratio) else ratio
    if r["capped"]:
        yield "simulation stopped early", "too many purchases to play through; results are partial", None
    if r["stuck"]:
        yield "blocker: cannot ever afford", ", ".join(r["stuck"]), None


def _percentile(values, share):
    ordered = sorted(values)
    return ordered[round(share * (len(ordered) - 1))]


def _spread_of(values):
    if not values:
        return None
    return {"p10": _percentile(values, 0.1), "median": _percentile(values, 0.5), "p90": _percentile(values, 0.9)}


def _by_name(results):
    groups = {}
    for r in results:
        groups.setdefault(r["name"], []).append(r)
    return groups


def check(model, results):
    """One finding per profile and problem, with the share of players it hits."""
    findings = []
    for name, group in _by_name(results).items():
        hits = {}
        for r in group:
            for problem, subject, value in _player_findings(model, r):
                hits.setdefault((problem, subject), []).append(value)
        for (problem, subject), values in hits.items():
            measured = [v for v in values if v is not None]
            findings.append({
                "player": name, "problem": problem, "subject": subject,
                "share_of_players": len(values) / len(group),
                "median": _percentile(measured, 0.5) if measured else None,
            })
        for item in model["items"]:
            ident = item["id"]
            if not any(ident in r["bought"] for r in group) and not any(
                    subject == ident or ident in group[0]["stuck"] for _, subject in hits):
                findings.append({"player": name, "problem": "never bought", "subject": ident,
                                 "share_of_players": 1.0, "median": None})
    return findings


def summarise(model, results):
    """A summary per profile. Its size does not grow with the number of players."""
    summary = []
    for name, group in _by_name(results).items():
        reached = {}
        for item in model["items"]:
            times = [r["bought"][item["id"]]["minutes"] for r in group if item["id"] in r["bought"]]
            days = [r["bought"][item["id"]]["day"] for r in group if item["id"] in r["bought"]]
            reached[item["id"]] = {
                "share_of_players": len(times) / len(group),
                "minutes": _spread_of(times),
                "median_day": _percentile(days, 0.5) if days else None,
            }
        summary.append({
            "name": name,
            "players": len(group),
            "played_hours": _spread_of([r["played_hours"] for r in group]),
            "longest_wait_minutes": _spread_of([r["longest_wait_minutes"] for r in group]),
            "rebirths": _spread_of([r["rebirths"] for r in group]),
            "reached": reached,
            "share_capped": sum(r["capped"] for r in group) / len(group),
        })
    return summary


def chart(results):
    """Purchases over play time, the median player of each profile, as a standalone SVG."""
    width, height, left, top, right, bottom = 720, 400, 56, 56, 20, 48
    results = [sorted(group, key=lambda r: r["purchases"])[len(group) // 2]
               for group in _by_name(results).values()]
    colors = ["#2a78d6", "#1baf7a", "#eda100", "#4a3aa7", "#e34948", "#e87ba4"]
    max_x = max((r["timeline"][-1][0] for r in results), default=0) or 1
    max_y = max((r["purchases"] for r in results), default=0) or 1

    def x(v):
        return left + (width - left - right) * v / max_x

    def y(v):
        return height - bottom - (height - top - bottom) * v / max_y

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" font-family="sans-serif" font-size="12" fill="#444">',
           f'<rect width="{width}" height="{height}" fill="#fcfcfb"/>',
           f'<text x="{left}" y="20" font-size="14">Purchases over minutes played</text>']
    step_y = max(1, math.ceil(max_y / 4))
    for vy in range(0, max_y + 1, step_y):
        out.append(f'<line x1="{left}" x2="{width - right}" y1="{y(vy):.1f}" y2="{y(vy):.1f}" stroke="#e4e4e1"/>')
        out.append(f'<text x="{left - 8}" y="{y(vy) + 4:.1f}" text-anchor="end">{vy:.0f}</text>')
    for i in range(5):
        vx = max_x * i / 4
        out.append(f'<text x="{x(vx):.1f}" y="{height - bottom + 18}" text-anchor="middle">{vx:.0f}</text>')
    out.append(f'<text x="{(left + width - right) / 2}" y="{height - 10}" text-anchor="middle">minutes played</text>')
    for index, r in enumerate(results):
        color = colors[index % len(colors)]
        points = [r["timeline"][0]]
        for px, py in r["timeline"][1:]:
            points += [(px, points[-1][1]), (px, py)]
        path = " ".join(f"{x(px):.1f},{y(py):.1f}" for px, py in points)
        out.append(f'<polyline points="{path}" fill="none" stroke="{color}" stroke-width="2"/>')
        lx = left + index * 130
        out.append(f'<rect x="{lx}" y="32" width="12" height="12" fill="{color}"/>')
        out.append(f'<text x="{lx + 18}" y="42">{escape(r["name"])}</text>')
    out.append("</svg>")
    return "\n".join(out)


def run(data):
    model = load(data)
    try:
        results = [simulate_player(model, p) for p in population(model)]
    except OverflowError:
        raise ModelError("prices or income grow too large; lower 'max', 'growth' or 'multiply_income'")
    return results, check(model, results)


def _json_safe(value):
    if isinstance(value, dict):
        return {k: _json_safe(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_safe(v) for v in value]
    if isinstance(value, float):
        return "unlimited" if math.isinf(value) else round(value, 2)
    return value


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("model")
    parser.add_argument("--svg", help="also write a chart to this file")
    args = parser.parse_args(argv)
    try:
        with open(args.model, encoding="utf-8") as handle:
            data = json.load(handle)
        results, findings = run(data)
    except (OSError, ValueError, AttributeError, TypeError) as error:
        print(f"Invalid model: {error}", file=sys.stderr)
        return 1
    if args.svg:
        os.makedirs(os.path.dirname(args.svg) or ".", exist_ok=True)
        with open(args.svg, "w", encoding="utf-8") as handle:
            handle.write(chart(results))
    output = {"profiles": summarise(load(data), results), "findings": findings}
    print(json.dumps(_json_safe(output), indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
