#!/usr/bin/env python3
"""
Inconsistency detector for ONEI's published demographic numbers.

The pipeline this belongs to has four layers:

  L1  REPORTED    what ONEI publishes, verbatim
  L2  INTERNAL    tests that use ONLY official numbers and check them against
                  each other and against the accounting identity. A failure here
                  is unarguable: the state's own figures contradict themselves.
  L3  EXTERNAL    destination registers and third-party series that bound the
                  official numbers from outside.
  L4  CORRECTED   the population scenarios and the excess-mortality estimate,
                  which consume L2/L3 as priors.

ONEI has published two versions of the 2021-2022 population. The tests run on the
CURRENT one (effective population, AEC 2025); the first published version is kept
only to show what the restatement changed.

This script is L2 and L3. It emits one record per test with the observed value,
the value implied by another official source, the residual, and a verdict.

Design rule: a test only fires on numbers that are BOTH official. Where an
external source is used it is labelled `external` and treated as a bound, never
as a truth value.

Outputs ``artifacts/consistency_report.json``.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(_SCRIPTS))

from constants import ARTIFACTS, DATA, get_claims  # noqa: E402

OUT = ARTIFACTS / "consistency_report.json"

# ---------------------------------------------------------------- L1 REPORTED
# Year-end population. CURRENT series: AEC 2025 tables 3.1 and 3.4 (effective
# population from 2021). FIRST published values for 2021-2022, since restated.
POP = {2019: 11_193_470, 2020: 11_181_595, 2021: 10_885_341, 2022: 10_428_733,
       2023: 10_055_968, 2024: 9_748_007, 2025: 9_434_593}
POP_FIRST = {**POP, 2021: 11_113_215, 2022: 11_089_511}
BIRTHS = {2021: 99_096, 2022: 95_403, 2023: 90_392, 2024: 71_358, 2025: 68_064}
# ONEI's declared net external migration (AEC 2025 table 3.21), and the values it
# first published for 2021-2022.
ONEI_MIG = {2021: -227_675, 2022: -431_913, 2023: -345_418, 2024: -251_221,
            2025: -245_264}
ONEI_MIG_FIRST = {2021: +169, 2022: +991}

# Every official death total we can find for a given year, with its provenance.
# Same year, same state, different numbers.
DEATH_SOURCES = {
    2021: {"onei_indicadores": 167_645, "who_submission": 167_675},
    2022: {"onei_first_reported": 129_049, "onei_published": 120_098,
           "who_submission": 120_108},
    2023: {"onei_indicadores": 117_739, "anuario_salud": 117_746,
           "who_submission": 117_749},
    2024: {"onei_yearbook": 128_098, "health_yearbook": 128_109},
    2025: {"onei_yearbook": 136_214, "health_yearbook": 136_107},
}

# ---------------------------------------------------------------- L3 EXTERNAL
# Lower bounds only. These are counts of Cubans recorded ARRIVING elsewhere, so
# they bound emigration from below; they are never treated as net migration.
US_ARRIVALS = {2021: 54_818, 2022: 313_506, 2023: 153_630, 2024: 145_124}
MULTI_DEST_FLOOR = {2022: 369_000, 2023: 330_000, 2024: 400_000}


def _canonical_deaths(year: int) -> int:
    """The figure the rest of the project uses."""
    return int(get_claims()["vital_series"]["deaths"][
        get_claims()["vital_series"]["years"].index(year)])


def t1_accounting_identity() -> list[dict]:
    """P(t) = P(t-1) + B(t) - D(t) + M(t). Solve for M and compare to declared."""
    out = []
    for y in range(2021, 2026):
        d = _canonical_deaths(y)
        implied = POP[y] - POP[y - 1] - BIRTHS[y] + d
        declared = ONEI_MIG.get(y)
        rec = {
            "test": "T1_accounting_identity",
            "year": y,
            "implied_net_migration": int(implied),
            "declared_net_migration": declared,
            "residual": None if declared is None else int(implied - declared),
            "severity": "info",
        }
        if declared is not None and abs(implied - declared) > 5_000:
            rec["severity"] = "high"
            rec["verdict"] = ("declared net migration does not reproduce the "
                              "published population path")
        elif declared is not None:
            rec["verdict"] = "internally consistent"
        else:
            rec["verdict"] = "no declared figure published for this year"
        out.append(rec)
    return out


def t2_multisource_deaths() -> list[dict]:
    """Same year, same state, different official death totals."""
    out = []
    for year, src in DEATH_SOURCES.items():
        if len(src) < 2:
            continue
        lo, hi = min(src.values()), max(src.values())
        spread = hi - lo
        rec = {
            "test": "T2_multisource_death_totals",
            "year": year,
            "sources": src,
            "spread": int(spread),
            "spread_pct": round(100 * spread / lo, 2),
            "canonical_used": _canonical_deaths(year),
            # Round 6: the 2022 spread is driven ENTIRELY by onei_first_reported
            # (129,049), which is a press report, not an ONEI table. The two
            # genuinely official 2022 totals differ by 10 deaths (0.008%). The
            # manuscript claimed T2 "uses only official sources"; it does not,
            # so the record now carries the distinction rather than the claim.
            "press_sourced_inputs": sorted(k for k in src if k == "onei_first_reported"),
            "spread_excluding_press_pct": round(
                100 * (max(v for k, v in src.items() if k != "onei_first_reported")
                       - min(v for k, v in src.items() if k != "onei_first_reported"))
                / lo, 3) if len(src) > 2 else None,
            "severity": "high" if spread / lo > 0.02 else "low",
            "verdict": ("sources disagree materially, but the spread depends on a "
                        "press-reported figure and is not internal to ONEI's "
                        "published tables"
                        if spread / lo > 0.02 and "onei_first_reported" in src
                        else "official sources disagree materially"
                        if spread / lo > 0.02
                        else "trivial disagreement between official sources"),
        }
        out.append(rec)
    return out


def t3_revision_seam() -> list[dict]:
    """
    Does a single year absorb a multi-year correction?

    Run on both series. On the first published one, 2023 absorbed the whole
    correction; on the current one the fall is spread over the years it happened.
    """
    out = []
    # Just above ONEI's own 2022 outflow of 431,913, which external arrival counts
    # (at least 369,000 that year) support.
    plausible_max = 450_000
    for name, pop in (("current", POP), ("first_published", POP_FIRST)):
        for y in range(2021, 2026):
            if name == "first_published" and y > 2023:
                continue
            drop = pop[y - 1] - pop[y]
            natural = _canonical_deaths(y) - BIRTHS[y]
            mig = drop - natural
            seam = mig > plausible_max
            out.append({
                "test": "T3_revision_seam",
                "series": name,
                "year": y,
                "population_drop": int(drop),
                "natural_decrease": int(natural),
                "implied_migration_component": int(mig),
                "external_plausible_annual_max": plausible_max,
                "excess_over_plausible": int(max(0, mig - plausible_max)),
                "severity": "info" if not seam else
                "superseded" if name == "first_published" else "high",
                "verdict": "the drop exceeds any documented annual emigration: a "
                           "backlog booked as one year's flow. ONEI has since "
                           "restated these years"
                if seam else "single-year change is within plausible annual flow",
            })
    return out


def t4_rate_vs_count() -> list[dict]:
    """A published crude death rate implies a denominator. Does it match?"""
    out = []
    # Anuario Estadistico de Salud 2023: 117,746 deaths at a CDR of 11.5/1000.
    checks = [{"year": 2023, "deaths": 117_746, "cdr": 11.5,
               "source": "Anuario Estadistico de Salud 2023"}]
    for c in checks:
        implied_pop = c["deaths"] / c["cdr"] * 1000
        published_end = POP[c["year"]]
        published_mid = 0.5 * (POP[c["year"] - 1] + POP[c["year"]])
        out.append({
            "test": "T4_rate_implies_denominator",
            "year": c["year"],
            "source": c["source"],
            "published_cdr_per_1000": c["cdr"],
            "implied_mid_year_population": int(round(implied_pop)),
            "published_mid_year_population": int(round(published_mid)),
            "published_end_year_population": published_end,
            "residual_vs_published_mid": int(round(implied_pop - published_mid)),
            "severity": "high" if abs(implied_pop - published_mid) > 2e5 else "low",
            "verdict": ("the rate and the population series cannot both be right"
                        if abs(implied_pop - published_mid) > 2e5
                        else "rate and denominator broadly reconcile"),
        })
    return out


def t5_external_contradiction() -> list[dict]:
    """Declared net migration against counts of Cubans recorded arriving abroad."""
    out = []
    for y, us in US_ARRIVALS.items():
        declared = ONEI_MIG.get(y)
        if declared is None:
            continue
        # Declared NET outflow, expressed as a positive number of leavers.
        declared_out = -declared if declared < 0 else 0
        rec = {
            "test": "T5_external_contradiction",
            "year": y,
            "declared_net_outflow": int(declared_out),
            "us_arrivals_only": int(us),
            "multi_destination_floor": MULTI_DEST_FLOOR.get(y),
            "shortfall_vs_us_only": int(max(0, us - declared_out)),
            "source_class": "external_lower_bound",
        }
        floor = MULTI_DEST_FLOOR.get(y)
        rec["shortfall_vs_multi_destination"] = (
            int(max(0, floor - declared_out)) if floor else None)
        if us > declared_out:
            rec["severity"] = "high"
            rec["verdict"] = ("more Cubans were recorded arriving in the US alone "
                              "than ONEI reports leaving for the entire world")
        elif floor and floor > declared_out:
            # The US-only test passes but the all-destination floor still bites.
            rec["severity"] = "high"
            rec["verdict"] = ("declared outflow clears the US-only floor but falls "
                              "below the multi-destination lower bound, so the "
                              "declared total cannot cover the recorded arrivals")
        else:
            rec["severity"] = "info"
            rec["verdict"] = "declared outflow exceeds every external lower bound"
        out.append(rec)
    return out


def t6_restatement() -> list[dict]:
    """How much did ONEI take off its own 2021-2022 population?"""
    out = []
    for y in (2021, 2022):
        cut_ = POP_FIRST[y] - POP[y]
        out.append({
            "test": "T6_restated_stock",
            "year": y,
            "first_published": POP_FIRST[y],
            "current": POP[y],
            "removed": int(cut_),
            "removed_pct": round(100 * cut_ / POP_FIRST[y], 1),
            "first_published_net_migration": ONEI_MIG_FIRST[y],
            "current_net_migration": ONEI_MIG[y],
            "severity": "superseded",
            "verdict": "official population lowered after publication; any rate or "
                       "loss computed on the first published figure is out of date",
        })
    return out


def main() -> None:
    tests = (t1_accounting_identity() + t2_multisource_deaths()
             + t3_revision_seam() + t4_rate_vs_count()
             + t5_external_contradiction() + t6_restatement())
    high = [t for t in tests if t.get("severity") == "high"]

    report = {
        "layers": {
            "L1_reported": "ONEI published series (this file, top)",
            "L2_internal": "T1-T4 and T6: official numbers against each other",
            "L3_external": "T5: destination registers as lower bounds",
            "L4_corrected": "scripts/model_population.py (population) and "
                            "scripts/attributable_mortality.py (deaths)",
        },
        "n_tests": len(tests),
        "n_high_severity": len(high),
        "tests": tests,
        "reading": (
            "T1 and T4 use only official sources, so a failure there is the state's "
            "own numbers contradicting each other. T2's 2022 failure depends on a "
            "press-reported pre-revision total: excluding it, the two official 2022 "
            "totals differ by 0.008%, so T2 is NOT internal to ONEI's tables. "
            "T5 uses external arrival "
            "counts, which bound emigration from below and never fix its level. "
            "T3 and T6 also cover the first published 2021-2022 figures, which ONEI "
            "has since restated. "
            "Nothing here identifies the true population: it identifies where the "
            "official series cannot be taken at face value, which is what the "
            "scenario priors in L4 are built to absorb."
        ),
    }
    OUT.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(f"CONSISTENCY REPORT — {len(tests)} tests, {len(high)} high severity\n")
    for t in tests:
        mark = "!!" if t.get("severity") == "high" else "  "
        print(f"{mark} [{t['test']}] {t.get('year','')}")
        for k, v in t.items():
            if k in ("test", "year", "severity", "verdict"):
                continue
            print(f"      {k}: {v}")
        if "verdict" in t:
            print(f"      -> {t['verdict']}")
        print()
    print("wrote", OUT)


if __name__ == "__main__":
    main()
