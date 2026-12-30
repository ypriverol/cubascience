# -*- coding: utf-8 -*-
"""Tests for the age groups behind figure i6."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import charts_leaders as cl
from constants import ARTIFACTS

POP = cl.population()
RES = cl.results()


def test_groups_add_up_to_the_official_totals():
    total = cl.year_end_totals()
    for y in (1950, 1960, 1991, 2007, 2017, 2020, 2021, 2024, 2025):
        assert abs(POP[y][3] - total[y]) < 1e-5, y


def test_mean_of_mid_years_reproduces_the_official_end_2025_ages():
    """The method used for the other years, tried on the year ONEI publishes."""
    mid = cl.mid_year_shares()
    share = mid[2025] + (mid[2025] - mid[2024]) / 2
    assert np.abs(share * POP[2025][3] - POP[2025][:3]).max() < 0.02


def test_five_year_total_is_the_model_result():
    s = json.loads((ARTIFACTS / "population_scenarios.json").read_text(encoding="utf-8"))["scenarios"]
    for got, name in zip(RES["change_end_2020_to_end_2025"]["all"], ("null", "upper")):
        assert abs(got + s[name]["loss_since_end_2020_pct"]) < 0.01, name


def test_light_red_area_matches_the_scenario_and_the_labels():
    s = json.loads((ARTIFACTS / "population_scenarios.json").read_text(encoding="utf-8"))["scenarios"]["upper"]
    early, high = cl.scenario(POP)
    for i, name in enumerate((*cl.GROUPS, "all")):
        _, edge = cl.lower_edge(POP, early, high, i)
        label = RES["change_end_2020_to_end_2025"][name][1]
        assert abs(100 * (edge[-1] / edge[0] - 1) - label) < 0.001, name
    assert abs(edge[-1] - s["pop_end_2025"] / 1e6) < 0.001


def test_parts_of_the_fall_at_20_49():
    parts = cl.why_20_49()
    assert abs(sum(parts.values()) - 100) < 0.2
    assert parts["emigration"] > 70 and parts["ageing"] > parts["deaths"]


def test_saved_results_are_current():
    assert json.loads(cl.OUT.read_text(encoding="utf-8")) == RES


if __name__ == "__main__":
    for fn in list(globals().values()):
        if callable(fn) and getattr(fn, "__name__", "").startswith("test_"):
            fn()
    print("ok")
