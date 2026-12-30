#!/usr/bin/env python3
"""
Directly age-standardised all-cause mortality for Cuba (WHO World Standard).

Why this exists
---------------
Cuba's crude death rate rose from 9.7 to 14.2 per 1,000 between 2019 and 2025,
and that number is routinely compared against Latin American averages of 6-9.
Most of that gap is age structure, not health: Cuba has the oldest population in
the region. Comparing Cuba's *crude* rate to anyone else's rate -- or, worse,
comparing a Cuban 75+ cause-specific rate to an all-ages regional rate -- is not
evidence of anything.

Direct standardisation removes the age structure:

    ASMR = sum_x w_x * (D_x / P_x) * 100,000

with w_x the WHO World Standard Population (Ahmad et al. 2001) weights. The
difference between the crude rate and the ASMR *is* the ageing contribution.

Data
----
Deaths by age: ONEI 3.15 for 2017-2022, Cuba's WHO submission for 2023, and the
Anuario Estadistico de Salud 2025 for 2024-2025, scaled to the national totals.
Population by age: ONEI 3.3 (2017-2020) and the revised effective-population
tables (2021-2025). Every year is directly standardised.

The top groups are 65-74, 75-84 and 85+, the finest the population tables give
for every year. ONEI 3.15 stops at 70+, so its 65+ total is split with Cuba's
WHO submission.

Outputs ``artifacts/age_standardised_mortality.json``.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(_SCRIPTS))

from constants import ARTIFACTS, get_claims  # noqa: E402
from mortality_data import (  # noqa: E402
    _population_rows, deaths_by_age5, deaths_by_age_for_year)

OUT = ARTIFACTS / "age_standardised_mortality.json"

# WHO World Standard Population 2000-2025 (Ahmad et al. 2001), percent.
WHO_STANDARD = {
    "0-4": 8.86, "5-9": 8.69, "10-14": 8.60, "15-19": 8.47, "20-24": 8.22,
    "25-29": 7.93, "30-34": 7.61, "35-39": 7.15, "40-44": 6.59, "45-49": 6.04,
    "50-54": 5.37, "55-59": 4.55, "60-64": 3.72,
    "65-74": 2.96 + 2.21, "75-84": 1.52 + 0.91, "85+": 0.63,
}

# ONEI 3.15 death-row label prefixes -> group
DEATH_ROWS = {
    "0-4": ("Menores de 5",), "5-9": ("5 - 9",), "10-14": ("10 - 14",),
    "15-19": ("15 - 19",), "20-24": ("20 - 24",), "25-29": ("25 - 29",),
    "30-34": ("30 - 34",), "35-39": ("35 - 39",), "40-44": ("40 - 44",),
    "45-49": ("45 - 49",), "50-54": ("50 - 54",), "55-59": ("55 - 59",),
    "60-64": ("60 - 64",),
}
OPEN_65 = ("65 - 69", "70 años y m")
OLDEST = {"65-74": ("65-69", "70-74"), "75-84": ("75-79", "80-84"), "85+": ("85+",)}

# ONEI 3.3 population keys. Single years 0-19 are summed.
POP_SINGLE = {
    "0-4": range(0, 5), "5-9": range(5, 10), "10-14": range(10, 15),
    "15-19": range(15, 20),
}
POP_GROUP = {g: g for g in ("20-24", "25-29", "30-34", "35-39", "40-44",
                            "45-49", "50-54", "55-59", "60-64")}


def _population_by_group(year: int) -> dict[str, float]:
    """Mid-year population at the granularity this standardisation needs."""
    vals = _population_rows(year)
    out = {g: sum(vals[str(a)] for a in rng) for g, rng in POP_SINGLE.items()}
    out.update({g: vals[k] for g, k in POP_GROUP.items()})
    for g, fine in OLDEST.items():
        if g == "85+":
            out[g] = vals["85 y más"]
        else:
            out[g] = vals[g] if g in vals else sum(vals[k] for k in fine)
    out["total"] = vals["Total"]
    return out


def _deaths_by_group(year: int) -> dict[str, float]:
    five = deaths_by_age5(year)
    oldest = {g: sum(five[a] for a in fine) for g, fine in OLDEST.items()}
    if year >= 2023:
        vs = get_claims()["vital_series"]
        total = dict(zip(vs["years"], vs["deaths"]))[year]
        out = {**{g: five[g] for g in DEATH_ROWS}, **oldest}
        return {g: v * total / sum(five.values()) for g, v in out.items()}
    dd = deaths_by_age_for_year(year)
    labels = dd["age_group"].str.strip()

    def _sum(pref) -> float:
        return float(dd.loc[labels.str.startswith(pref), "deaths"].sum())
    out = {g: _sum(pref) for g, pref in DEATH_ROWS.items()}
    n65 = _sum(OPEN_65)
    out.update({g: n65 * v / sum(oldest.values()) for g, v in oldest.items()})
    scale = 1 + _sum(("Ignorado",)) / sum(out.values())
    return {g: v * scale for g, v in out.items()}


def standardise(year: int) -> dict:
    deaths, pops = _deaths_by_group(year), _population_by_group(year)
    wsum = sum(WHO_STANDARD.values())
    asmr = sum(
        (WHO_STANDARD[g] / wsum) * (deaths[g] / pops[g]) * 100_000
        for g in WHO_STANDARD
    )
    total_pop, total_deaths = pops["total"], sum(deaths.values())
    crude = total_deaths / total_pop * 100_000
    return {
        "year": year,
        "total_deaths": int(round(total_deaths)),
        "mid_year_population": int(round(total_pop)),
        "crude_per_100k": round(crude, 1),
        "age_standardised_per_100k": round(asmr, 1),
        "ageing_gap_per_100k": round(crude - asmr, 1),
        "pct_of_crude_explained_by_age_structure": round(100 * (crude - asmr) / crude, 1),
        "age_specific_per_1000": {g: round(deaths[g] / pops[g] * 1000, 3)
                                  for g in WHO_STANDARD},
    }


def main() -> None:
    rows = [standardise(y) for y in range(2017, 2026)]
    by = {r["year"]: r for r in rows}

    # Indirect check: registered over expected deaths on the 2019 schedule.
    am = json.loads((ARTIFACTS / "attributable_mortality.json").read_text(encoding="utf-8"))
    smr = {r["year"]: round(r["registered_deaths"]
                            / (r["registered_deaths"] - r["excess_registered_only"]), 3)
           for r in am["by_year"] if r["year"] <= 2025}

    def change(y: int) -> dict:
        return {k: round(100 * (by[y][f] / by[2019][f] - 1), 1) for k, f in
                (("crude_pct", "crude_per_100k"),
                 ("age_standardised_pct", "age_standardised_per_100k"))}

    out = {
        "standard": "WHO World Standard Population 2000-2025 (Ahmad et al. 2001)",
        "method": "direct standardisation, 16 age groups to 85+",
        "sources": {
            "deaths": "ONEI 3.15 (2017-2022), WHO Mortality Database (2023), "
                      "Anuario Estadistico de Salud 2025 (2024-2025)",
            "population": "ONEI 3.3 (2017-2020), revised effective population "
                          "(2021-2025)"},
        "standardised": rows,
        "smr_vs_2019_schedule": smr,
        "change_2019_to_2022": change(2022),
        "change_2019_to_2025": change(2025),
        "caveats": [
            "All-cause only; causes are in cause_specific_standardised.json.",
            "Registered deaths, with no allowance for under-registration.",
        ],
    }
    OUT.write_text(json.dumps(out, indent=2), encoding="utf-8")

    print(f"Direct age standardisation, {out['standard']}\n")
    print(f"{'year':>5} {'deaths':>9} {'crude/100k':>11} {'ASMR/100k':>10} "
          f"{'% of crude from age':>20} {'SMR':>7}")
    for r in rows:
        print(f"{r['year']:>5} {r['total_deaths']:>9,} {r['crude_per_100k']:>11.1f} "
              f"{r['age_standardised_per_100k']:>10.1f} "
              f"{r['pct_of_crude_explained_by_age_structure']:>19.1f}% "
              f"{smr.get(r['year'], float('nan')):>7.3f}")
    for y in (2022, 2025):
        c = change(y)
        print(f"2019 -> {y}: crude {c['crude_pct']:+.1f}%, "
              f"age-standardised {c['age_standardised_pct']:+.1f}%")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
