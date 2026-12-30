# -*- coding: utf-8 -*-
"""Tests for the restated end-2021 base and the no-double-count rule."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))

import model_population as mp
from constants import DATA

OFFICIAL = pd.read_csv(DATA / "onei" / "effective_population_2019_2025.csv").set_index("year")


def test_base_is_the_restated_official_stock():
    assert mp.P2021 == OFFICIAL.loc[2021, "end_year_population"]
    assert mp.P2021_FIRST_PUBLISHED == OFFICIAL.loc[2021, "first_published_end_year_population"]
    assert mp.RESTATED == mp.P2021_FIRST_PUBLISHED - mp.P2021 == 227_874


def test_net_emigration_equals_the_official_migration_table():
    """R is a residual of the identity; ONEI's table 3.21 must give the same number."""
    assert mp.R == -OFFICIAL.loc[2022:2025, "net_external_migration"].sum()


def test_null_scenario_returns_the_official_population():
    out = mp.closed_form(mp.SCENARIOS["null"])
    assert abs(out["pop_end_2025"] - OFFICIAL.loc[2025, "end_year_population"]) < 1


def test_overstatement_is_not_subtracted_twice():
    """Only the part of the prior above ONEI's own correction may be removed."""
    rng = np.random.default_rng(1)
    for name in ("conservative", "central", "upper"):
        scale, a, b = mp.SCENARIOS[name]["U0"]
        prior = scale * rng.beta(a, b, 1_000_000)
        simulated = np.maximum(prior - mp.RESTATED, 0).mean()
        used = mp.closed_form(mp.SCENARIOS[name])["U0"]
        assert abs(used - simulated) < 500, (name, used, simulated)
        assert used < prior.mean(), name


def test_loss_since_end_2021_leaves_out_earlier_emigrants():
    """gap = loss since end-2021 + people already abroad but still counted then."""
    for name, s in mp.SCENARIOS.items():
        out = mp.closed_form(s)
        assert abs(out["loss_since_end_2021"] + out["U0"] - out["gap_vs_official_2021"]) < 1, name
        start = mp.P2021 - out["U0"]
        assert abs(out["loss_since_end_2021_pct"] - 100 * (1 - out["pop_end_2025"] / start)) < 1e-6, name


def test_five_year_loss():
    """From end-2020: ONEI's own 2021 decline plus the loss since end-2021."""
    assert mp.P2020 == OFFICIAL.loc[2020, "end_year_population"]
    for name, s in mp.SCENARIOS.items():
        out = mp.closed_form(s)
        five = mp.loss_since_end_2020(out)
        first = mp.P2020 - mp.P2021
        assert abs(five["loss_since_end_2020"] - first - out["loss_since_end_2021"]) < 1, name
        start = mp.P2020 - out["U0"]
        assert abs(five["loss_since_end_2020_pct"] - 100 * (1 - out["pop_end_2025"] / start)) < 1e-6, name
        late = five["loss_since_end_2020_pct_if_u0_left_in_2021"]
        assert abs(late - 100 * (1 - out["pop_end_2025"] / mp.P2020)) < 1e-6, name
        assert late >= five["loss_since_end_2020_pct"] - 1e-6, name
        by_year = list(five["loss_since_end_2020_pct_by_year"].values())
        assert by_year == sorted(by_year) and len(by_year) == 5, name


def test_scenarios_are_ordered():
    pops = [mp.closed_form(mp.SCENARIOS[s])["pop_end_2025"]
            for s in ("null", "conservative", "central", "upper")]
    assert pops == sorted(pops, reverse=True), pops


if __name__ == "__main__":
    for fn in list(globals().values()):
        if callable(fn) and getattr(fn, "__name__", "").startswith("test_"):
            fn()
    print("ok")
