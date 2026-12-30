#!/usr/bin/env python3
"""
Which other official series can check Cuba's death count?

The death register is published by the same state whose population figures had to
be restated, so the excess-mortality estimate is tested against series that are
collected by other offices for other purposes: pensions, marriages, electricity,
hospital activity, schools and the electoral roll.

A series is only useful as a death counter if it passes two tests that can fail:

  STABILITY  before the crisis (to 2019) it kept a steady relation to registered
             deaths: the ratio strays 5% or less from its own straight trend, and
             the correlation with deaths is at least 0.7.
  CONTROL    it shows the 2021 COVID wave, which the register itself recorded.
             The implied 2021 rise over 2017-2019 must be at least half of the
             registered one, and not above twice.

The limits are working choices, not a published standard; the numbers behind each
verdict are in the output, including the spread without removing the trend.

Series that fail are reported as failing, with the reason. Three other official
series do not count deaths at all but do test the POPULATION the death rates are
divided by, and they are reported separately.

Outputs ``artifacts/mortality_proxies.json``.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

_SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(_SCRIPTS))

from constants import ARTIFACTS, DATA, get_claims  # noqa: E402
from mortality_data import (  # noqa: E402
    _population_rows, deaths_by_age5, registered_deaths_series)

OUT = ARTIFACTS / "mortality_proxies.json"
MAX_SPREAD, MIN_R = 0.05, 0.70
CONTROL = (0.5, 2.0)
REF = (2017, 2018, 2019)

# Deaths-related candidates. `ended` is derived: last year's pensioners plus new
# awards minus this year's pensioners, which is mostly deaths of pensioners.
CANDIDATES = {
    "survivor_pension_awards": "New survivor pensions (widows, orphans, parents)",
    "pensions_ended": "Pensions that ended",
    "marriages": "Marriages",
    "residential_electricity_gwh": "Residential electricity use",
    "hospital_admissions": "Hospital admissions",
    "care_home_residents": "Residents of homes for the elderly",
}
WHY = {
    "survivor_pension_awards": "Each award follows the death of a worker or "
        "pensioner with dependants, and is handled by the social security "
        "institute and not by the death register.",
    "pensions_ended": "A pension usually ends when the pensioner dies.",
    "marriages": "Follows closed registry offices in 2020-2021, the couples who "
        "married once they reopened, same-sex marriage from late 2022, and "
        "emigration.",
    "residential_electricity_gwh": "Follows blackouts, prices and appliances.",
    "hospital_admissions": "Follows admission policy and the supply of beds, "
        "staff and medicines. It rose in 2021 because COVID cases were admitted "
        "for isolation, and fell below 2019 while deaths rose.",
    "care_home_residents": "Follows the number of places available.",
}


def load() -> dict[str, pd.Series]:
    d = pd.read_csv(DATA / "proxies" / "official_annual_series.csv")
    s = {k: g.set_index("year")["value"].astype(float) for k, g in d.groupby("series")}
    stock, new = s["pension_beneficiaries"], s["pension_new_awards"]
    s["pensions_ended"] = (stock.shift(1) + new - stock).dropna()
    return s


def assess(proxy: pd.Series, deaths: pd.Series) -> dict:
    """Stability before 2020, the 2021 control, and what the series implies after."""
    ratio = (proxy / deaths).dropna()
    pre = ratio[ratio.index <= 2019]
    r = float(np.corrcoef(proxy[pre.index], deaths[pre.index])[0, 1])
    cv = float(pre.std(ddof=1) / pre.mean())
    x, y = pre.index.to_numpy(float), np.log(pre.to_numpy())
    f = stats.linregress(x, y)
    spread = float(np.sqrt(np.sum((y - f.intercept - f.slope * x) ** 2) / (len(x) - 2)))

    ref_p, ref_d = proxy[list(REF)].mean(), deaths[list(REF)].mean()
    rise = {int(y): round(100 * (proxy[y] / ref_p - 1), 1) for y in proxy.index if y > 2019}
    rise_d = {y: round(100 * (deaths[y] / ref_d - 1), 1) for y in rise}
    control = rise[2021] / rise_d[2021]
    stable = spread <= MAX_SPREAD and r >= MIN_R
    sees = CONTROL[0] <= control <= CONTROL[1]
    return {
        "pre_crisis_years": [int(pre.index.min()), int(pre.index.max())],
        "ratio_to_deaths_mean": round(float(pre.mean()), 4),
        "ratio_spread_around_trend_pct": round(100 * spread, 1),
        "ratio_spread_no_trend_pct": round(100 * cv, 1),
        "correlation_with_deaths": round(r, 2),
        "change_vs_2017_2019_pct": rise,
        "registered_deaths_change_pct": rise_d,
        "share_of_2021_wave_seen": round(control, 2),
        "passes_stability": bool(stable),
        "passes_control": bool(sees),
        "usable_as_death_signal": bool(stable and sees),
    }


def implied_hidden(proxy: pd.Series, deaths: pd.Series, years: list[int],
                   detrend: bool) -> dict:
    """
    Deaths implied by the proxy at its pre-crisis ratio, against the register.

    The years are pooled because a pension claim can follow the death by months.
    With `detrend`, the ratio continues its own pre-crisis trend. The interval is
    a 90% prediction interval for the ratio.
    """
    ratio = (proxy / deaths).dropna()
    pre = ratio[ratio.index <= 2019]
    x, y = pre.index.to_numpy(float), np.log(pre.to_numpy())
    n, target = len(x), float(np.mean(years))
    if detrend:
        f = stats.linregress(x, y)
        mu = f.intercept + f.slope * target
        dof = n - 2
        s = np.sqrt(np.sum((y - f.intercept - f.slope * x) ** 2) / dof)
        lev = 1 / n + (target - x.mean()) ** 2 / np.sum((x - x.mean()) ** 2)
    else:
        mu, dof = y.mean(), n - 1
        s, lev = y.std(ddof=1), 1 / n
    half = stats.t.ppf(0.95, dof) * s * np.sqrt(1 / len(years) + lev)
    pooled = np.log(proxy[years].sum() / deaths[years].sum())
    pct = lambda z: round(100 * (float(np.exp(z)) - 1), 1)  # noqa: E731
    return {"years": years, "ratio_trend_continued": detrend,
            "implied_minus_registered_pct": pct(pooled - mu),
            "p05": pct(pooled - mu - half), "p95": pct(pooled - mu + half)}


def monthly_model(first: int) -> dict:
    """
    Excess against a linear trend in monthly deaths fitted to `first`-2019.

    Counts only: it ignores emigration, so the expected deaths are too many after
    2021 and the excess is a LOWER bound. The approach is the one of Karlinsky and
    Kobak 2021 (eLife 10:e69336).
    """
    d = pd.read_csv(DATA / "proxies" / "monthly_deaths_marriages.csv")
    days = {1: 31, 2: 28.25, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30,
            10: 31, 11: 30, 12: 31}

    def row(y, m):
        return [y + (m - 0.5) / 12 - 2018] + [float(m == k) for k in range(1, 13)]
    fit = d[(d.year >= first) & (d.year <= 2019)]
    X = np.array([row(y, m) for y, m in zip(fit.year, fit.month)])
    Y = np.array([v / days[m] for v, m in zip(fit.deaths, fit.month)])
    b, *_ = np.linalg.lstsq(X, Y, rcond=None)
    dof = len(Y) - 13
    s = float(np.sqrt(np.sum((Y - X @ b) ** 2) / dof))
    C = np.linalg.inv(X.T @ X) * s * s
    reg, w = registered_deaths_series(), np.array(list(days.values()))
    vs = get_claims()["vital_series"]
    reg.update(dict(zip(vs["years"], vs["deaths"])))
    G = {y: (np.array([row(y, m) for m in days]) * w[:, None]).sum(0)
         for y in range(2020, 2026)}
    by = {y: int(round(reg[y] - g @ b)) for y, g in G.items()}
    g = sum(G[y] for y in range(2021, 2026))
    half = stats.t.ppf(0.95, dof) * np.sqrt(g @ C @ g + 5 * np.sum(w ** 2) * s * s)
    tot = sum(by[y] for y in range(2021, 2026))
    return {"fit_from": first, "excess_by_year": by, "excess_2021_2025": tot,
            "p05": int(round(tot - half)), "p95": int(round(tot + half))}


def denominator_checks(s: dict[str, pd.Series]) -> dict:
    """
    Do independent registers agree with the RESTATED population?

    Every ratio uses the population at the end of the year named: the electoral
    cycle ends with the national vote early the next year, and a school year
    spans the year's end. That is the mean of the two mid-year tables around it.
    The first published series stops at mid-2022, so its end-2022 figures are the
    first published year-end total times the mid-2022 share aged 16 and over, and
    children aged 5-10 in mid-2022 taken as aged 6-11 a year later.
    """
    old = pd.read_excel(sorted((DATA / "onei").glob("3.3*"))[0], header=None)

    def first_published(year: int) -> dict[str, float]:
        c = next(j for j in range(old.shape[1]) if isinstance(old.iloc[0, j], str)
                 and old.iloc[0, j].startswith("3.3") and f"año {year}" in old.iloc[0, j])
        return {str(old.iloc[i, c]).strip(): float(old.iloc[i, c + 1])
                for i in range(8, old.shape[0])
                if isinstance(old.iloc[i, c], str) and pd.notna(old.iloc[i, c + 1])}

    def adults(r):  # 16 and over
        return r["Total"] - sum(r[str(a)] for a in range(16))

    def kids(r, first=6):
        return sum(r[str(a)] for a in range(first, first + 6))

    roll, sch = s["electoral_roll_national"], s["enrolled_age_6_11"]
    mean2 = lambda f, a, b: 0.5 * (f(a) + f(b))  # noqa: E731
    pop = _population_rows
    ends = pd.read_csv(DATA / "onei" / "effective_population_2019_2025.csv").set_index("year")
    old22 = first_published(2022)
    old_adults = (ends.first_published_end_year_population[2022]
                  * adults(old22) / old22["Total"])
    electoral = {
        "2012-13": round(roll[2012] / mean2(lambda y: adults(pop(y)), 2012, 2013), 3),
        "2017-18": round(roll[2017] / mean2(lambda y: adults(pop(y)), 2017, 2018), 3),
        "2022-23, restated population":
            round(roll[2022] / mean2(lambda y: adults(pop(y)), 2022, 2023), 3),
        "2022-23, first published population":
            round(roll[2022] / old_adults, 3),
    }
    school = {
        "2021-22, first published population":
            round(sch[2021] / (0.5 * (kids(first_published(2021)) + kids(old22))), 3),
        "2022-23, first published population":
            round(sch[2022] / (0.5 * (kids(old22) + kids(old22, 5))), 3),
    }
    for y in (2021, 2022, 2023, 2024):
        school[f"{y}-{y - 1999}, restated population"] = round(
            sch[y] / mean2(lambda t: kids(pop(t)), y, y + 1), 3)

    # Households with an electricity account, and the people per account.
    gwh, kwh = s["residential_electricity_gwh"], s["residential_kwh_per_customer_month"]
    accounts = gwh * 1e6 / (kwh * 12)
    people = pd.Series({y: pop(int(y))["Total"] for y in accounts.index})
    ppa = people / accounts
    pre = ppa[ppa.index <= 2019]
    f = stats.linregress(pre.index.to_numpy(float), np.log(pre.to_numpy()))
    exp_trend = float(np.exp(f.intercept + f.slope * 2024))
    homes = {"at the 2019 household size": accounts[2024] - people[2024] / ppa[2019],
             "if households had kept shrinking as before":
                 accounts[2024] - people[2024] / exp_trend}
    return {
        "electoral_roll_over_population_16_plus": electoral,
        "enrolled_over_population_6_11": school,
        "people_per_electricity_account": {int(y): round(v, 2) for y, v in ppa.items()},
        "electricity_accounts_m": {int(y): round(v / 1e6, 2) for y, v in accounts.items()},
        "homes_equivalent_of_missing_people_2024":
            {k: int(round(v, -4)) for k, v in homes.items()},
    }


def cohort_change() -> dict:
    """
    Each birth cohort in ONEI's own tables: people in mid-2020, people five years
    older in mid-2025, and deaths in between. Following the same people leaves
    ageing out of the comparison.
    """
    G = [f"{a}-{a + 4}" for a in range(0, 85, 5)] + ["85+"]

    def five(y):
        r = _population_rows(y)
        o = {g: sum(r[str(a)] for a in range(5 * i, 5 * i + 5)) for i, g in enumerate(G[:4])}
        o.update({g: r[g] for g in G[4:17] if g in r})
        o["65+"] = r["65 y más"]
        return o
    a, b, D = five(2020), five(2025), {y: deaths_by_age5(y) for y in range(2020, 2026)}
    # (year, weight in the window, share of the cohort already in the next group)
    W = [(2020, 0.5, 0.05), (2021, 1, 0.2), (2022, 1, 0.4), (2023, 1, 0.6),
         (2024, 1, 0.8), (2025, 0.5, 0.95)]
    # Share of each year's deaths at ages 0-4 among children born after mid-2020.
    # It is above their share of that age group because most of these deaths are
    # infants. The cohort aged 0-4 in mid-2020 takes the rest.
    born_after = {2020: 0.4, 2021: 0.6, 2022: 0.7, 2023: 0.8, 2024: 0.9, 2025: 1.0}
    rows = []
    for i, g in enumerate(G[:12]):
        n = G[i + 1]
        stay = lambda y, f: 1 - (born_after[y] if g == "0-4" else f)  # noqa: B023, E731
        dead = sum(w * (D[y][g] * stay(y, f) + D[y][n] * f) for y, w, f in W)
        rows.append({"age_2020": g, "age_2025": n, "people_2020": a[g],
                     "people_2025": b[n], "deaths": dead})
    return {"rows": rows, "a": a, "b": b, "D": D, "W": W, "G": G, "born_after": born_after}


def emigrants_by_cohort() -> dict[str, float]:
    """
    Net emigrants by age in mid-2020, up to mid-2025, from official tables alone:
    each birth cohort's population in 2020, minus its deaths, minus what is left.
    """
    c = cohort_change()
    a, b, D, W, G = (c[k] for k in ("a", "b", "D", "W", "G"))
    left = {r["age_2020"]: r["people_2020"] - r["people_2025"] - r["deaths"]
            for r in c["rows"]}
    old = {y: sum(D[y][g] for g in G[13:]) for y in D}
    left["60+"] = (a["60-64"] + a["65+"] - b["65+"]
                   - sum(w * (D[y]["60-64"] * (1 - f) + old[y]) for y, w, f in W))
    vs = get_claims()["vital_series"]
    births = dict(zip(vs["years"], vs["births"]))
    left["born after mid-2020"] = (
        sum(w * births[y] for y, w, _ in W) - b["0-4"]
        - sum(w * c["born_after"][y] * D[y]["0-4"] for y, w, _ in W))
    return left


def emigrant_age_profile() -> dict:
    """Age of net emigrants when they left, mid-2020 to mid-2025."""
    left = emigrants_by_cohort()
    total = sum(left.values())
    # Half of the cohort aged 55-59 in 2020 was 60 or over when it left.
    sixty = left["60+"] + 0.5 * left["55-59"]
    child = left["born after mid-2020"] + left["0-4"] + left["5-9"] + 0.5 * left["10-14"]
    return {
        "net_emigrants_implied": int(round(total)),
        "pct_aged_60_plus_at_departure": round(100 * sixty / total, 1),
        "pct_aged_under_15_at_departure": round(100 * child / total, 1),
        "pct_aged_15_59_at_departure": round(100 * (total - sixty - child) / total, 1),
    }


def run() -> dict:
    s = load()
    deaths = s["registered_deaths"]
    screen = {}
    for k, label in CANDIDATES.items():
        screen[k] = {"label": label, "what_drives_it": WHY[k], **assess(s[k], deaths)}
    awards, ended = s["survivor_pension_awards"], s["pensions_ended"]
    return {
        "rules": {"max_ratio_spread_around_trend_pct": 100 * MAX_SPREAD, "min_correlation": MIN_R,
                  "share_of_2021_wave_required": list(CONTROL)},
        "screen": screen,
        "implied_unregistered_deaths": {
            "survivor_pension_awards_2021_2022":
                implied_hidden(awards, deaths, [2021, 2022], True),
            "survivor_pension_awards_2021_2022_flat_ratio":
                implied_hidden(awards, deaths, [2021, 2022], False),
            "pensions_ended_2021_2022": implied_hidden(ended, deaths, [2021, 2022], False),
            "survivor_pension_awards_2023_2024":
                implied_hidden(awards, deaths, [2023, 2024], True),
            "pensions_ended_2023_2024": implied_hidden(ended, deaths, [2023, 2024], False),
            "reading": "Above zero would point to deaths missing from the register. "
                       "2023-2024 is weaker evidence: a pension worth little and "
                       "relatives abroad both reduce claims.",
        },
        "monthly_count_models": [monthly_model(2013), monthly_model(2015)],
        "denominator_checks": denominator_checks(s),
        "emigrant_age_profile": emigrant_age_profile(),
        "cohort_change_mid2020_mid2025": [
            {**{k: r[k] if isinstance(r[k], str) else int(round(r[k])) for k in r},
             "gone_pct": round(100 * (1 - r["people_2025"] / r["people_2020"]), 1)}
            for r in cohort_change()["rows"]],
        "not_found": "No official series of burials, cremations or coffins, and no "
                     "count of empty homes, was found in the yearbooks consulted.",
    }


def main() -> None:
    out = run()
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"{'series':<50}{'spread %':>10}{'(raw)':>7}{'corr':>6}{'2021 seen':>11}{'usable':>8}")
    for v in out["screen"].values():
        print(f"{v['label']:<50}{v['ratio_spread_around_trend_pct']:>10}"
              f"{v['ratio_spread_no_trend_pct']:>7}{v['correlation_with_deaths']:>6}"
              f"{v['share_of_2021_wave_seen']:>11}{str(v['usable_as_death_signal']):>8}")
    for k in ("implied_unregistered_deaths", "monthly_count_models",
              "denominator_checks", "emigrant_age_profile"):
        print(f"\n{k}\n{json.dumps(out[k], indent=1, ensure_ascii=False)}")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
