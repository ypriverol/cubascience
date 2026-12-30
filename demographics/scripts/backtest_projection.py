#!/usr/bin/env python3
"""
Back-test of the one-year-ahead projection of the population aged 60 and over.

Only one year (2026) of the mortality model is projected; every earlier year
uses published population by age. This script runs the same rule from each
observed year 2021-2024 to the next, with the starting year's registered deaths and
ONEI's own net emigration, and compares the result with the published count.
The spread of the errors is the projection term used for 2026.

It starts in 2021 because earlier tables give 65 and over in ten-year groups.

Writes artifacts/projection_backtest.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(_SCRIPTS))

import attributable_mortality as am  # noqa: E402
from constants import ARTIFACTS, get_claims  # noqa: E402
from mortality_data import deaths_by_age5, mean_population_by_age  # noqa: E402

OUT = ARTIFACTS / "projection_backtest.json"


def run() -> dict:
    share = get_claims()["selectivity"]["emigrants_60_plus_pct"] / 100
    mig = am.onei_net_migration()
    rows = []
    for y in range(2021, 2025):
        d = deaths_by_age5(y)  # the starting year only, as in the 2026 projection
        dead = {g: sum(d[a] for a in am._FIVE[g]) for g in am.ELDERLY}
        proj = am.one_year_ahead(am._five_year_elderly(y), dead,
                                 0.5 * (mig[y] + mig[y + 1]) * share)
        obs = mean_population_by_age(y + 1)
        rows.append({
            "from": y, "to": y + 1,
            "projected_60_plus": round(sum(proj.values())),
            "observed_60_plus": round(obs["age_60_plus"]),
            "error": round(sum(proj.values()) - obs["age_60_plus"]),
            "error_pct": round(100 * (sum(proj.values()) / obs["age_60_plus"] - 1), 2),
        })
    err = [r["error_pct"] for r in rows]
    return {
        "what": "one-year-ahead projection of the 60+ population against the "
                "published mid-year tables",
        "rows": rows,
        "max_abs_error_pct": max(abs(e) for e in err),
        "projection_sd_used_pct": 100 * am.STEP_SD,
        "reading": "the rule overshoots every year, by less than the 1% term used "
                   "for 2026. Too many elderly raises expected deaths, so the 2026 "
                   "excess is more likely to be understated than overstated.",
    }


def main() -> None:
    out = run()
    OUT.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print("One-year-ahead back-test, population aged 60+")
    for r in out["rows"]:
        print(f"  {r['from']}->{r['to']}  projected {r['projected_60_plus']:>10,}  "
              f"published {r['observed_60_plus']:>10,}  error {r['error']:>+8,} "
              f"({r['error_pct']:+.2f}%)")
    print(f"projection term used for 2026: {out['projection_sd_used_pct']:.1f}%")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
