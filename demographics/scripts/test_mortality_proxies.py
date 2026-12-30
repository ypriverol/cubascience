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


if __name__ == "__main__":
    for fn in list(globals().values()):
        if callable(fn) and getattr(fn, "__name__", "").startswith("test_"):
            fn()
    print("ok")
