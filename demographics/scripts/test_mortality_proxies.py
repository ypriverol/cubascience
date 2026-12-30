# -*- coding: utf-8 -*-
"""Tests for the official series used as checks on registered deaths."""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import mortality_proxies as px
from constants import ARTIFACTS, DATA

ART = json.loads((ARTIFACTS / "mortality_proxies.json").read_text(encoding="utf-8"))


def test_every_value_names_its_source():
    with open(DATA / "proxies" / "official_annual_series.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert rows and all(r["source"].strip() and r["unit"].strip() for r in rows)
    keys = [(r["series"], r["year"]) for r in rows]
    assert len(keys) == len(set(keys))


def test_verdicts_follow_the_stated_rules():
    lo, hi = px.CONTROL
    for name, s in ART["screen"].items():
        stable = (s["ratio_spread_around_trend_pct"] <= 100 * px.MAX_SPREAD
                  and s["correlation_with_deaths"] >= px.MIN_R)
        control = lo <= s["share_of_2021_wave_seen"] <= hi
        assert s["usable_as_death_signal"] == (stable and control), name


def test_only_the_pension_series_are_usable():
    usable = {n for n, s in ART["screen"].items() if s["usable_as_death_signal"]}
    assert usable == {"survivor_pension_awards", "pensions_ended"}


def test_2023_2024_is_reported_as_not_confirmed():
    """The two usable series do not show the registered rise; that must stay visible."""
    d = ART["implied_unregistered_deaths"]
    for name in ("survivor_pension_awards_2023_2024", "pensions_ended_2023_2024"):
        assert d[name]["p95"] < 0, name


def test_cohort_change_agrees_with_the_published_tables():
    """Same people in 2020 and 2025; young adults rarely die, so nearly all the fall is emigration."""
    rows = {r["age_2020"]: r for r in px.cohort_change()["rows"]}
    a, b, dead = (sum(rows[g][k] for g in ("20-24", "25-29"))
                  for k in ("people_2020", "people_2025", "deaths"))
    assert (a, b) == (1_433_834, 1_095_022)
    assert 0.23 < 1 - b / a < 0.24 and dead / a < 0.005


def test_deaths_at_ages_0_to_4_are_counted_once():
    """The cohort aged 0-4 in mid-2020 and the children born later share these deaths."""
    c = px.cohort_change()
    for y, _, f in c["W"]:
        later = c["born_after"][y]
        assert f <= later <= 1  # infants weigh more in deaths than in population
    row = next(r for r in c["rows"] if r["age_2020"] == "0-4")
    own = sum(w * (1 - c["born_after"][y]) * c["D"][y]["0-4"] for y, w, _ in c["W"])
    born = sum(w * c["born_after"][y] * c["D"][y]["0-4"] for y, w, _ in c["W"])
    older = sum(w * f * c["D"][y]["5-9"] for y, w, f in c["W"])
    assert abs(row["deaths"] - own - older) < 1e-6
    assert abs(own + born - sum(w * c["D"][y]["0-4"] for y, w, _ in c["W"])) < 1e-6


def test_both_population_versions_use_the_same_date():
    """Without a restatement the two electoral ratios would be equal, so they must share a date."""
    r = px.denominator_checks(px.load())
    roll, school = r["electoral_roll_over_population_16_plus"], r["enrolled_over_population_6_11"]
    assert roll["2022-23, restated population"] == 0.937
    assert roll["2022-23, first published population"] == 0.88
    for y, first in (("2021-22", 0.966), ("2022-23", 0.957)):
        assert school[f"{y}, first published population"] == first
        assert school[f"{y}, restated population"] > first


if __name__ == "__main__":
    for fn in list(globals().values()):
        if callable(fn) and getattr(fn, "__name__", "").startswith("test_"):
            fn()
    print("ok")
