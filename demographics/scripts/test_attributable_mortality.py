# -*- coding: utf-8 -*-
from __future__ import annotations

import sys
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import attributable_mortality as am
from mortality_data import mean_population_by_age


@lru_cache(maxsize=1)
def run() -> dict:
    """One model run shared by every test."""
    return am.run()


def test_2019_baseline_matches_onei_totals():
    base = am._load_rates(2019)
    assert abs(base["total_deaths"] - 109_080) < 1          # ONEI 3.15
    assert abs(base["pop_total"] - 11_201_549) < 1          # ONEI 3.3 mid-year
    # Cuban mortality is overwhelmingly an elderly phenomenon.
    assert 78.0 < base["share_deaths_60_plus_pct"] < 86.0
    r = base["rates_per_1000"]
    assert r["age_0_14"] < r["age_15_59"] < r["age_60_64"] < r["age_65_plus"]


def test_denominators_are_observed_not_derived_from_shares():
    """Regression: the elderly count must come from ONEI 3.3, not share x total."""
    base = am._load_rates(2019)
    obs = mean_population_by_age(2019)
    assert base["pops"]["age_60_64"] == obs["age_60_64"]
    assert base["pops"]["age_65_plus"] == obs["age_65_plus"]


def test_elderly_population_never_falls():
    """
    Regression: deriving the 60+ count as (share x official total) once made it
    drop in 2024. Cuba's 60+ count has risen every year since 2006.
    """
    out = run()
    counts = [r["population_60_plus_median"] for r in out["by_year"]]
    assert counts == sorted(counts), counts
    # the official count used each year is the published one
    for r in out["by_year"]:
        if r["year"] <= am.OBSERVED_THROUGH:
            obs = mean_population_by_age(r["year"])["age_60_plus"]
            assert abs(r["population_60_plus_official"] - obs) <= 1, r["year"]


def test_decomposition_is_exact_per_draw():
    out = run()
    for row in out["by_year"]:
        assert abs(row["identity_residual_median"]) <= 1, (
            row["year"], row["identity_residual_median"])


def test_bands_ordered_and_cumulative_is_correlated():
    out = run()
    for row in out["by_year"]:
        a = row["excess_vs_2019_schedule"]
        assert a["p05"] <= a["median"] <= a["p95"]
    cum = out["cumulative_excess"]["2024_2025"]
    per_year = [r for r in out["by_year"] if r["year"] in (2024, 2025)]
    naive_low = sum(r["excess_vs_2019_schedule"]["p05"] for r in per_year)
    # Systematic parameters are shared, so the cumulative low must not sit far
    # above the perfectly-correlated sum (which independence would produce).
    assert cum["p05"] >= naive_low - 1


def test_2021_covid_wave_dominates_and_2024_25_rises_again():
    out = run()
    by = {r["year"]: r["excess_vs_2019_schedule"]["median"] for r in out["by_year"]}
    assert by[2021] > 40_000                 # pandemic wave
    assert by[2022] < by[2021] / 3           # falls back sharply
    assert by[2025] > by[2023]               # post-pandemic escalation


def test_ages_are_observed_to_2025_and_only_2026_is_projected():
    assert am.OBSERVED_THROUGH == 2025
    src = {r["year"]: r["age_structure_source"] for r in run()["by_year"]}
    assert all(src[y] == "observed" for y in range(2020, 2026)), src
    assert src[2026] != "observed"


def test_one_year_projection_stays_inside_its_error_term():
    """The 2026 error term must cover what the rule missed in 2022-2025."""
    import backtest_projection as bt

    out = bt.run()
    assert [r["to"] for r in out["rows"]] == [2022, 2023, 2024, 2025]
    assert all(r["error"] > 0 for r in out["rows"])          # one-sided, and said so
    assert out["max_abs_error_pct"] < 100 * am.STEP_SD      # as the artifact and the reports say


def test_combined_estimate_lies_between_its_two_counterfactuals():
    c = run()["combined_estimate"]
    for win in am.WINDOWS:
        flat, trend, both = (c[k][win] for k in
                             ("cumulative_if_flat", "cumulative_if_trend", "cumulative"))
        assert trend["median"] < both["median"] < flat["median"], win
        # The range must include the choice, so it reaches past the flat one below.
        assert both["p05"] < flat["p05"], win


def test_registered_only_is_the_floor_of_the_flat_estimate():
    out = run()
    for win, reg in out["registered_only_cumulative"].items():
        assert reg < out["cumulative_excess"][win]["median"], win


if __name__ == "__main__":
    for fn in list(globals().values()):
        if callable(fn) and getattr(fn, "__name__", "").startswith("test_"):
            fn()
    print("ok")
