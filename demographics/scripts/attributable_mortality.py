#!/usr/bin/env python3
"""
Excess mortality in Cuba, 2020-2026, against stated counterfactuals.

Two quantities are reported and must not be mixed:

  1. EXCESS VS THE 2019 SCHEDULE. Deaths above what 2019 age-specific rates give
     on each year's population. It comes with an exact decomposition of the rise
     in deaths into population size, ageing and age-specific rates.
  2. COMBINED ESTIMATE. The same deaths, but averaged over two counterfactuals
     (rates flat at 2019, or continuing Cuba's own pre-crisis trend) so that the
     choice of counterfactual is inside the range instead of outside it.

Neither is a cause-of-death attribution: the same formula gives a large number
for 2021, which is a pandemic.

Method
------
Age groups: {0-14, 15-59, 60-64, 65-74, 75-84, 85+}. With m_a the 2019 rates and
P_{a,t} the mid-year population,

    E_t     = sum_a m_a * P_{a,t}
    size    = (P_t - P_2019) * E_ref / P_2019,   E_ref = sum_a m_a * P_{a,2019}
    ageing  = sum_a m_a (P_{a,t} - P_{a,2019}) - size
    rate    = D_t * Dfac - E_t

so D_t*Dfac - E_ref = size + ageing + rate holds exactly in every draw.

Population
----------
2019-2020 ages come from ONEI table 3.3 (old workbook), 2021-2025 from the
revised effective-population tables. All six years are OBSERVED; only 2026 is
projected, one year ahead. The central branch removes the extra emigrants that
the central population scenario assumes, 8% of them aged 60 or over.

Pre-crisis trend
----------------
Registered deaths over expected deaths (2017-2019 rates, same six age groups) for
each year 2006-2019. Population by age is available for all 14 years, so the gap
in the older deaths-by-age workbook (2009-2012) no longer matters.

Outputs ``artifacts/attributable_mortality.json``.
"""
from __future__ import annotations

import json
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy import stats
from scipy.stats import beta as beta_dist

_SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(_SCRIPTS))

import model_population as mp  # noqa: E402
from constants import ARTIFACTS, DATA, get_claims  # noqa: E402
from mortality_data import (  # noqa: E402
    OBSERVED_THROUGH,
    deaths_by_age5,
    deaths_by_age_for_year,
    mean_population_by_age,
    registered_deaths_series,
)

OUT = ARTIFACTS / "attributable_mortality.json"

N = 200_000
SEED = 2028
BASE_YEAR = 2019
YEARS = [2020, 2021, 2022, 2023, 2024, 2025, 2026]
TREND_CENTRE = 2018          # centre of the 2017-2019 reference schedule
P_TREND = 0.5                # weight of the trend counterfactual when combined
STEP_SD = 0.010              # one-year-ahead error of the 60+ projection; see
                             # backtest_projection.py, which measures it

ELDERLY = ("age_60_64", "age_65_74", "age_75_84", "age_85_plus")
OLDEST = ELDERLY[1:]
GROUPS = ("age_0_14", "age_15_59") + ELDERLY

# ONEI 3.15 quinquennial labels -> groups. 3.15 stops at an open 70+ group, so
# its 65+ total is split with the WHO five-year detail.
_G0_14 = ("Menores de 5", "5 - 9", "10 - 14")
_G15_59 = (
    "15 - 19", "20 - 24", "25 - 29", "30 - 34", "35 - 39",
    "40 - 44", "45 - 49", "50 - 54", "55 - 59",
)
_G60_64 = ("60 - 64",)
_G65 = ("65 - 69", "70 años y m")

_FIVE = {
    "age_0_14": ("0-4", "5-9", "10-14"),
    "age_15_59": ("15-19", "20-24", "25-29", "30-34", "35-39", "40-44",
                  "45-49", "50-54", "55-59"),
    "age_60_64": ("60-64",), "age_65_74": ("65-69", "70-74"),
    "age_75_84": ("75-79", "80-84"), "age_85_plus": ("85+",),
}


def official_end() -> dict[int, float]:
    """Official year-end population, revised series; 2026 is the null scenario."""
    import pandas as pd
    d = pd.read_csv(DATA / "onei" / "effective_population_2019_2025.csv")
    out = {int(y): float(p) for y, p in zip(d["year"], d["end_year_population"])}
    out[2026] = mp.closed_form(mp.SCENARIOS["null"])["pop_end_2026"]
    return out


def onei_net_migration() -> dict[int, float]:
    """Net emigration by calendar year as a positive number (AEC 2025 table 3.21)."""
    import pandas as pd
    d = pd.read_csv(DATA / "onei" / "effective_population_2019_2025.csv")
    d = d.dropna(subset=["net_external_migration"])
    out = {int(y): -float(m) for y, m in zip(d["year"], d["net_external_migration"])}
    out[2026] = float(np.dot(mp.MIG26, mp.MIG26_P))
    return out


def extra_emigrants_end() -> dict[int, float]:
    """
    Cumulative emigrants the CENTRAL scenario adds to ONEI's count, year end.

    The residual end-2021 overstatement plus (M - 1) times ONEI's yearly net
    emigration. Zero before end-2021, where the scenario makes no claim.
    """
    c = mp.closed_form(mp.SCENARIOS["central"])
    mig = onei_net_migration()
    out, cum = {2019: 0.0, 2020: 0.0}, c["U0"]
    out[2021] = cum
    for y in range(2022, 2027):
        if y <= 2025:
            cum += (c["M"] - 1) * mig[y]
        out[y] = cum
    return out


def _model_d_path() -> dict[int, float]:
    """Central-scenario year-end population path (persons)."""
    c, off, mig = mp.closed_form(mp.SCENARIOS["central"]), official_end(), onei_net_migration()
    extra = extra_emigrants_end()
    vs = get_claims()["vital_series"]
    reg = dict(zip(vs["years"], vs["deaths"]))
    out = {y: off[y] - extra[y] for y in range(2019, 2026)}
    hidden = 0.0
    for y in range(2022, 2026):
        hidden += reg[y] * (c["Dfac"] - 1)
        out[y] -= hidden
    out[2026] = c["pop_end_2026"]
    return out


def _midyear(path_end: dict[int, float], year: int) -> float:
    prev = path_end.get(year - 1, path_end[year])
    return 0.5 * (prev + path_end[year])


# Kept as a module value because other scripts import it.
OFFICIAL_END = official_end()


def _load_rates(year: int) -> dict:
    """Age-group death rates per 1,000 in `year` (2017-2022)."""
    dd = deaths_by_age_for_year(year)
    labels = dd["age_group"].str.strip()

    def _sum(prefixes: tuple[str, ...]) -> float:
        return float(dd.loc[labels.str.startswith(prefixes), "deaths"].sum())

    coarse = {"age_0_14": _sum(_G0_14), "age_15_59": _sum(_G15_59),
              "age_60_64": _sum(_G60_64), "age_65_plus": _sum(_G65)}
    unknown = float(dd.loc[labels.str.startswith("Ignorado"), "deaths"].sum())
    known = sum(coarse.values())
    total = known + unknown
    coarse = {g: v * (1 + unknown / known) for g, v in coarse.items()}

    # Split 65+ with Cuba's own WHO submission, keeping the ONEI 65+ total.
    who = deaths_by_age5(year)
    old = {g: sum(who[a] for a in _FIVE[g]) for g in OLDEST}
    deaths = {g: coarse[g] for g in ("age_0_14", "age_15_59", "age_60_64")}
    deaths.update({g: coarse["age_65_plus"] * v / sum(old.values())
                   for g, v in old.items()})
    deaths["age_65_plus"] = coarse["age_65_plus"]

    p = mean_population_by_age(year)
    keys = GROUPS + ("age_65_plus",)
    return {
        "deaths": deaths,
        "pops": {g: p[g] for g in keys},
        "pop_total": p["total"],
        "rates_per_1000": {g: deaths[g] / p[g] * 1000.0 for g in keys},
        "total_deaths": total,
        "cdr_per_1000": total / p["total"] * 1000.0,
        "share_deaths_60_plus_pct": 100.0
        * (deaths["age_60_64"] + deaths["age_65_plus"]) / total,
    }


def one_year_ahead(five: dict[str, float], deaths: dict[str, float],
                   elderly_emigrants: float) -> dict[str, float]:
    """
    Move the 55+ population one year forward: a fifth of each five-year group
    ages into the next, then deaths and elderly emigrants are removed.
    """
    out = {
        "age_60_64": five["60-64"] * 0.8 + five["55-59"] * 0.2,
        "age_65_74": five["65-69"] + five["70-74"] * 0.8 + five["60-64"] * 0.2,
        "age_75_84": five["75-79"] + five["80-84"] * 0.8 + five["70-74"] * 0.2,
        "age_85_plus": five["85+"] + five["80-84"] * 0.2,
    }
    n = sum(out.values())
    return {g: v - deaths[g] - elderly_emigrants * v / n for g, v in out.items()}


def _five_year_elderly(year: int) -> dict[str, float]:
    from mortality_data import _population_rows
    r = _population_rows(year)
    out = {g: r[g] for g in ("55-59", "60-64", "65-69", "70-74", "75-79", "80-84")}
    out["85+"] = r["85 y más"]
    return out


def population_by_group(elderly_share: float) -> dict[int, dict[str, float]]:
    """Official mid-year population in the six groups: observed to 2025, then 2026."""
    ages = {}
    for y in range(BASE_YEAR, OBSERVED_THROUGH + 1):
        p = mean_population_by_age(y)
        ages[y] = {g: p[g] for g in GROUPS}
    d25 = deaths_by_age5(2025)
    dead = {g: sum(d25[a] for a in _FIVE[g]) for g in ELDERLY}
    mig = 0.5 * (onei_net_migration()[2025] + onei_net_migration()[2026])
    nxt = one_year_ahead(_five_year_elderly(2025), dead, mig * elderly_share)
    young = _midyear(OFFICIAL_END, 2026) - sum(nxt.values())
    s = ages[2025]["age_0_14"] / (ages[2025]["age_0_14"] + ages[2025]["age_15_59"])
    nxt.update({"age_0_14": young * s, "age_15_59": young * (1 - s)})
    ages[2026] = nxt
    return ages


def _schedule_2017_2019() -> dict[str, float]:
    b = [_load_rates(y) for y in (2017, 2018, 2019)]
    return {g: sum(x["deaths"][g] for x in b) / sum(x["pops"][g] for x in b) * 1000
            for g in GROUPS}


def _baseline_sensitivity(base: dict) -> dict:
    """2017-2019 rates against the 2019 anchor."""
    alt = _schedule_2017_2019()
    return {
        "alt_baseline": "pooled 2017-2019 age-specific rates",
        "rates_per_1000": {g: round(v, 3) for g, v in alt.items()},
        "ratio_to_2019": {g: round(alt[g] / base["rates_per_1000"][g], 4) for g in GROUPS},
        "note": "The alternative baseline moves expected deaths by well under 1%.",
    }


def pre_crisis_smr() -> dict[int, float]:
    """Registered / expected deaths, 2017-2019 schedule, for 2006-2019."""
    sched, reg = _schedule_2017_2019(), registered_deaths_series()
    out = {}
    for y in range(2006, 2020):
        p = mean_population_by_age(y)
        out[y] = reg[y] / sum(sched[g] / 1000 * p[g] for g in GROUPS)
    return out


def _pre_crisis_trend() -> dict:
    """
    Cuba's age-adjusted mortality trend before 2020.

    Three fits, because the answer depends on the window and on whether the
    2012 census break in the population tables is modelled:
      * 2006-2019, log-linear;
      * 2006-2019 with a level shift from 2013;
      * 2013-2019, log-linear.
    """
    smr = pre_crisis_smr()
    out = {"smr_2017_2019_schedule": {y: round(v, 4) for y, v in smr.items()}}

    def _ols(years, step=False):
        y = np.log([smr[t] for t in years])
        cols = [np.ones(len(years)), np.array(years, float) - TREND_CENTRE]
        if step:
            cols.append(np.array([1.0 if t >= 2013 else 0.0 for t in years]))
        X = np.column_stack(cols)
        b, *_ = np.linalg.lstsq(X, y, rcond=None)
        r = y - X @ b
        dof = len(y) - X.shape[1]
        se = float(np.sqrt(r @ r / dof * np.linalg.inv(X.T @ X)[1, 1]))
        t = float(stats.t.ppf(0.975, dof))
        return {
            "n_years": len(y), "dof": dof,
            "annual_pct": round(100 * float(b[1]), 3), "se_pct": round(100 * se, 3),
            "p_value": round(float(2 * stats.t.sf(abs(b[1]) / se, dof)), 4),
            "ci95_pct": [round(100 * (float(b[1]) - t * se), 3),
                         round(100 * (float(b[1]) + t * se), 3)],
        }

    out["fits"] = {
        "2006_2019": _ols(range(2006, 2020)),
        "2006_2019_with_2013_break": _ols(range(2006, 2020), step=True),
        "2013_2019": _ols(range(2013, 2020)),
    }
    out["verdict"] = (
        "Age-adjusted mortality was rising before the crisis in every fit "
        "(+0.4 to +1.0% a year). The rise is significant without the 2013 break "
        "term and not significant with it, so its size is uncertain while its "
        "sign is not contradicted. The official life-expectancy series, which "
        "fell between 2011-2013 and 2018-2020, points the same way.")
    return out


def _slope_draws(rng: np.random.Generator, trend: dict, n: int) -> np.ndarray:
    """Annual log-slope: the three fits in equal parts, each with its own error."""
    fits = list(trend["fits"].values())
    k = rng.integers(0, len(fits), n)
    t = np.column_stack([rng.standard_t(f["dof"], n) for f in fits])
    mu = np.array([f["annual_pct"] for f in fits]) / 100
    se = np.array([f["se_pct"] for f in fits]) / 100
    return mu[k] + se[k] * t[np.arange(n), k]


@lru_cache(maxsize=1)
def _shared_draws() -> tuple[dict[str, np.ndarray], dict]:
    """
    Every random input, drawn once from one seeded stream. All re-runs (frozen
    terms, alternative shares) reuse them, so differences between runs are the
    change made and not simulation noise.
    """
    rng = np.random.default_rng(SEED)
    trend = _pre_crisis_trend()
    draws = {
        "rate_noise": rng.normal(1.0, 0.02, N),
        "dfac": 1.0 + 0.09 * beta_dist.ppf(rng.random(N), 1.8, 3.2),
        "use_d": rng.random(N) < 0.5,
        "pop_noise": rng.normal(1.0, 0.02, N),
        # Error in the official 60+ count itself: the tables are observed but
        # they come from the register whose reliability is in question.
        "old_z": rng.normal(0.0, 0.015, N),
        "use_trend": rng.random(N) < P_TREND,
        "slope": _slope_draws(rng, trend, N),
        "step_2026": rng.normal(0.0, STEP_SD, N),
    }
    return draws, trend


def _q(x: np.ndarray) -> dict[str, int]:
    lo, med, hi = np.percentile(x, [5, 50, 95])
    return {"p05": int(round(float(lo))), "median": int(round(float(med))),
            "p95": int(round(float(hi)))}


WINDOWS = {"2020_2025": (2020, 2025), "2021_2025": (2021, 2025),
           "2022_2025_post_covid": (2022, 2025), "2024_2025": (2024, 2025)}


def counterfactual_sensitivity(expected: dict[int, float], reg: dict[int, float],
                               dfac: float, trend: dict) -> dict:
    """How far does the CHOICE of counterfactual move the answer?"""
    fits = trend["fits"]
    cases = {
        "cuba_trend_2013_2019": fits["2013_2019"]["annual_pct"] / 100,
        "cuba_trend_2006_2019": fits["2006_2019"]["annual_pct"] / 100,
        "cuba_trend_2006_2019_with_break":
            fits["2006_2019_with_2013_break"]["annual_pct"] / 100,
        "flat_2019_schedule_AS_USED": 0.0,
        "improvement_0.5pct_yr": -0.005,
        "improvement_1.0pct_yr": -0.010,
    }
    out: dict = {}
    cum: dict = {}
    for label, d in cases.items():
        exc = {y: reg[y] * dfac - expected[y] * (1 + d) ** (y - BASE_YEAR)
               for y in range(2021, 2026)}
        out[label] = {"annual_drift_pct": round(100 * d, 3),
                      "excess_2025": int(round(exc[2025]))}
        cum[label] = {"2021_2025": int(round(sum(exc.values()))),
                      "2022_2025": int(round(sum(v for y, v in exc.items() if y > 2021)))}
    out["cumulative"] = cum
    out["_range"] = {
        "low": min(v["excess_2025"] for k, v in out.items() if "excess_2025" in v),
        "high": max(v["excess_2025"] for k, v in out.items() if "excess_2025" in v)}
    out["dfac_symmetric_variant"] = {
        "excess_2025": int(round((reg[2025] - expected[2025]) * dfac)),
        "note": "Dfac applied to 2019 as well: only a CHANGE in completeness "
                "since 2019 then counts as excess.",
    }
    out["pre_crisis_trend_fitted"] = trend
    return out


def _variance_attribution() -> dict:
    """Freeze each uncertainty term in turn; how much of the 2025 range goes?"""
    def width(r):
        x = [q for q in r["by_year"] if q["year"] == 2025][0]["excess_vs_2019_schedule"]
        return x["p95"] - x["p05"]
    full = width(run(with_sensitivity=False))
    out = {}
    for term in ("elderly_count", "dfac", "rate_noise", "pop_path", "pop_noise"):
        w = width(run(with_sensitivity=False, freeze=term))
        out[term] = {"band_width": w,
                     "share_of_width_removed_pct": round(100 * (full - w) / full, 1)}
    return {
        "full_band_width_2025": full,
        "by_term": out,
        "largest_term": max(out, key=lambda k: out[k]["share_of_width_removed_pct"]),
        "note": "Terms INSIDE the simulation only. The counterfactual choice is in "
                "the combined estimate, not in this band.",
    }


def _elderly_share_sensitivity() -> dict:
    """Re-run at 0%, the assumed 8%, and 16% of the extra emigrants aged 60+."""
    out = {}
    for label, share in (("0pct", 0.0), ("8pct_as_used", None), ("16pct", 0.16)):
        r = run(share_override=share, with_sensitivity=False)
        yr = {x["year"]: x for x in r["by_year"]}
        out[label] = {
            "excess_2025": yr[2025]["excess_vs_2019_schedule"]["median"],
            "cumulative_2022_2025": r["cumulative_excess"]["2022_2025_post_covid"]["median"],
        }
    return {
        "parameter": "claims.selectivity.emigrants_60_plus_pct",
        "class": "expert_prior",
        "excess_2025": {k: v["excess_2025"] for k, v in out.items()},
        "cumulative_2022_2025": {k: v["cumulative_2022_2025"] for k, v in out.items()},
        "swing_2025": round((out["16pct"]["excess_2025"]
                             - out["0pct"]["excess_2025"]) / 2),
        "swing_cumulative": round((out["16pct"]["cumulative_2022_2025"]
                                   - out["0pct"]["cumulative_2022_2025"]) / 2),
        "note": "With observed ages this share only applies to the extra emigrants "
                "of the central scenario, so its effect is small.",
    }


def run(share_override: float | None = None, with_sensitivity: bool = True,
        freeze: str | None = None) -> dict:
    draws, trend = _shared_draws()
    base = _load_rates(BASE_YEAR)
    claims = get_claims()
    vs = claims["vital_series"]
    reg_by_year = dict(zip(vs["years"], vs["deaths"]))
    reg_by_year[2026] = int(round(reg_by_year[2025] * mp.D26_LIFT))
    elderly_share = (float(claims["selectivity"]["emigrants_60_plus_pct"]) / 100.0
                     if share_override is None else share_override)

    m, p19, pop19 = base["rates_per_1000"], base["pops"], base["pop_total"]
    ages = population_by_group(elderly_share)
    extra_end, d_path = extra_emigrants_end(), _model_d_path()

    # Systematic parameters: drawn once and shared by every year.
    rate_noise, dfac, use_d, pop_noise, old_z = (
        draws[k] for k in ("rate_noise", "dfac", "use_d", "pop_noise", "old_z"))
    if freeze == "rate_noise":
        rate_noise = np.ones(N)
    elif freeze == "dfac":
        dfac = np.full(N, 1.0 + 0.09 * beta_dist.mean(1.8, 3.2))
    elif freeze == "pop_path":
        use_d = np.zeros(N, dtype=bool)
    elif freeze == "pop_noise":
        pop_noise = np.ones(N)
    elif freeze == "elderly_count":
        old_z = np.zeros(N)

    # Counterfactual for the combined estimate.
    use_trend = draws["use_trend"]
    slope = np.where(use_trend, draws["slope"], 0.0)

    results, excess, combined, med_expected = [], {}, {}, {}
    for year in YEARS:
        a = ages[year]
        # Extra emigrants of the central branch by mid-year.
        extra_mid = 0.5 * (extra_end[year - 1] + extra_end[year])
        n_old = sum(a[g] for g in ELDERLY)
        keep_old = 1 - np.where(use_d, extra_mid * elderly_share / n_old, 0.0)
        noise = old_z if year > 2020 else 0.0
        if year > OBSERVED_THROUGH:
            noise = noise + draws["step_2026"]
        pa = {g: a[g] * keep_old * (1 + noise) for g in ELDERLY}

        p_tot = np.where(use_d, _midyear(d_path, year), _midyear(OFFICIAL_END, year))
        p_tot = p_tot * pop_noise
        young = p_tot - sum(pa.values())
        s = a["age_0_14"] / (a["age_0_14"] + a["age_15_59"])
        pa.update({"age_0_14": young * s, "age_15_59": young * (1 - s)})

        rates = {g: m[g] * rate_noise / 1000.0 for g in GROUPS}
        expected = sum(rates[g] * pa[g] for g in GROUPS)
        e_ref = sum(rates[g] * p19[g] for g in GROUPS)
        reg = float(reg_by_year[year])
        total = reg * dfac
        rate_effect = total - expected
        size_effect = (p_tot - pop19) * e_ref / pop19
        ageing_effect = sum(rates[g] * (pa[g] - p19[g]) for g in GROUPS) - size_effect
        excess[year] = rate_effect
        combined[year] = total - expected * np.exp(slope * (year - BASE_YEAR))
        med_expected[year] = float(np.median(expected))

        up = max(np.median(ageing_effect) + np.median(rate_effect), 1.0)
        results.append({
            "year": year,
            "age_structure_source": "observed" if year <= OBSERVED_THROUGH
            else "projected one year from 2025",
            "registered_deaths": int(reg),
            "total_deaths_incl_unregistered": _q(total),
            "expected_deaths_2019_schedule": _q(expected),
            "population_60_plus_median": int(round(float(np.median(
                sum(pa[g] for g in ELDERLY))))),
            "population_60_plus_official": int(round(n_old)),
            "excess_vs_2019_schedule": _q(rate_effect),
            "excess_combined": _q(combined[year]),
            "excess_registered_only": int(round(
                reg - sum(m[g] / 1000 * a[g] for g in GROUPS))),
            "excess_per_100k_official_stock": round(
                float(np.median(rate_effect)) / _midyear(OFFICIAL_END, year) * 1e5, 1),
            "ageing_effect_vs_2019": _q(ageing_effect),
            "population_size_effect_vs_2019": _q(size_effect),
            "unregistered_deaths": _q(total - reg),
            "identity_residual_median": round(float(np.median(
                (total - e_ref) - (size_effect + ageing_effect + rate_effect)))),
            "share_of_death_rise_from_ageing_pct": round(
                float(100.0 * np.median(ageing_effect) / up), 1),
        })

    def _cum(d: dict, lo: int, hi: int) -> dict[str, int]:
        return _q(sum(v for y, v in d.items() if lo <= y <= hi))

    return {
        "method": "indirect age standardisation on six age groups to 85+; 2019 rates "
                  "from ONEI 3.15 deaths (65+ split with Cuba's WHO submission) over "
                  "ONEI 3.3 mid-year population; population by age observed "
                  "2019-2025, projected for 2026 only",
        "n_draws": N,
        "seed": SEED,
        "base_year": BASE_YEAR,
        "base_2019": {
            "total_deaths": int(round(base["total_deaths"])),
            "mid_year_population": int(round(base["pop_total"])),
            "cdr_per_1000": round(base["cdr_per_1000"], 3),
            "share_of_deaths_at_60_plus_pct": round(base["share_deaths_60_plus_pct"], 1),
            "rates_per_1000": {g: round(v, 3) for g, v in base["rates_per_1000"].items()},
            "population_by_group": {g: int(round(v)) for g, v in base["pops"].items()},
        },
        "baseline_sensitivity": _baseline_sensitivity(base),
        "elderly_share_sensitivity": _elderly_share_sensitivity()
        if with_sensitivity else None,
        "variance_attribution": _variance_attribution() if with_sensitivity else None,
        "counterfactual_sensitivity": counterfactual_sensitivity(
            med_expected, {y: float(reg_by_year[y]) for y in YEARS},
            float(np.median(dfac)), trend),
        "by_year": results,
        "cumulative_excess": {k: _cum(excess, *w) for k, w in WINDOWS.items()},
        "combined_estimate": {
            "what": "excess deaths averaged over two counterfactuals: 2019 rates held "
                    f"flat (weight {1 - P_TREND:.0%}) and Cuba's pre-crisis trend "
                    f"continued (weight {P_TREND:.0%}; three fits in equal parts, "
                    "each with its own standard error)",
            "cumulative": {k: _cum(combined, *w) for k, w in WINDOWS.items()},
            "cumulative_if_flat": {k: _q(sum(
                v[~use_trend] for y, v in combined.items() if w[0] <= y <= w[1]))
                for k, w in WINDOWS.items()},
            "cumulative_if_trend": {k: _q(sum(
                v[use_trend] for y, v in combined.items() if w[0] <= y <= w[1]))
                for k, w in WINDOWS.items()},
        },
        "registered_only_cumulative": {
            k: sum(r["excess_registered_only"] for r in results
                   if w[0] <= r["year"] <= w[1]) for k, w in WINDOWS.items()},
        "caveats": [
            "Population by age is observed for 2019-2025, but it is ONEI's own table; "
            "an independent error term on the 60+ count is included.",
            "Excess deaths are an association with the crisis period, not a "
            "cause-of-death attribution.",
            "Registered deaths for 2026 are a scenario continuation (+4% on 2025).",
            "Dfac is shared with the central population scenario, so this is not "
            "independent of the headcount.",
        ],
    }


def main() -> None:
    out = run()
    OUT.write_text(json.dumps(out, indent=2), encoding="utf-8")
    b = out["base_2019"]
    print(f"2019: {b['total_deaths']:,} deaths on {b['mid_year_population']:,} mid-year "
          f"population, CDR {b['cdr_per_1000']:.2f}, {b['share_of_deaths_at_60_plus_pct']}% at 60+")
    print(f"  rates/1000: {b['rates_per_1000']}")
    print(f"{'yr':>5} {'reg':>8} {'60+pop':>10} {'expected':>9} {'size':>8} {'ageing':>8} "
          f"{'vs 2019 schedule':>26} {'combined':>26} {'reg-only':>9}")
    for r in out["by_year"]:
        a, c = r["excess_vs_2019_schedule"], r["excess_combined"]
        print(f"{r['year']:>5} {r['registered_deaths']:>8,} {r['population_60_plus_median']:>10,} "
              f"{r['expected_deaths_2019_schedule']['median']:>9,} "
              f"{r['population_size_effect_vs_2019']['median']:>8,} "
              f"{r['ageing_effect_vs_2019']['median']:>8,} "
              f"{a['median']:>9,} [{a['p05']:,}..{a['p95']:,}] "
              f"{c['median']:>9,} [{c['p05']:,}..{c['p95']:,}] {r['excess_registered_only']:>9,}")
    for name, d in (("vs 2019 schedule", out["cumulative_excess"]),
                    ("combined", out["combined_estimate"]["cumulative"])):
        print(f"\ncumulative, {name}:")
        for k, v in d.items():
            print(f"  {k}: {v['median']:,} [{v['p05']:,}..{v['p95']:,}]")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
