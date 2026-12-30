#!/usr/bin/env python3
"""
Figures for the checks on the excess-mortality estimate.

f16  Six official series against registered deaths, each indexed to its own
     2017-2019 mean. A usable check rises with deaths in 2021.
f17  Excess deaths 2021-2025 under each method, with ranges.

Reads artifacts/mortality_proxies.json, artifacts/attributable_mortality.json and
data/proxies/official_annual_series.csv.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt

_SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(_SCRIPTS))

from constants import ARTIFACTS  # noqa: E402
from mortality_proxies import REF, load  # noqa: E402
from plot_style import (  # noqa: E402
    BASE, BLUE, INK, INK2, ORANGE, SUB, apply_style, save_ms, style_ax,
)

NAMES = {"en": ["f16_proxies.png", "f17_excess_methods.png"],
         "es": ["f16_proxies_es.png", "f17_excess_methods_es.png"]}
ORDER = ["survivor_pension_awards", "pensions_ended", "hospital_admissions",
         "marriages", "residential_electricity_gwh", "care_home_residents"]
T = {
    "en": {
        "names": ["New survivor pensions", "Pensions that ended", "Hospital admissions",
                  "Marriages", "Home electricity use", "Residents of care homes"],
        "why": ["follows deaths until 2022", "follows deaths until 2022",
                "COVID isolation, then fewer beds", "closed offices, then a rush",
                "blackouts, not deaths", "places available"],
        "deaths": "Registered deaths",
        "title": "Pension registers saw the 2021 deaths; marriages and electricity did not",
        "sub": "Each series and registered deaths (grey), 2017–2019 average = 100. "
               "Blue: usable check. Orange: not usable.",
        "f17": "Excess deaths in Cuba, 2021–2025, by method",
        "f17s": "Thousands of deaths. Bars are 90% ranges.",
        "rows": ["Best range: both\nreferences combined", "2019 death rates\nheld constant",
                 "Pre-2020 rise in\ndeath rates continued", "Registered deaths only,\n2019 death rates",
                 "Simple trend in monthly\ndeaths (too low: ignores\nemigration)"],
    },
    "es": {
        "names": ["Nuevas pensiones de sobrevivientes", "Pensiones que terminaron",
                  "Ingresos hospitalarios", "Matrimonios", "Electricidad en los hogares",
                  "Residentes en hogares de ancianos"],
        "why": ["sigue a las muertes hasta 2022", "sigue a las muertes hasta 2022",
                "aislamiento por COVID, luego menos camas", "oficinas cerradas, luego avalancha",
                "apagones, no muertes", "plazas disponibles"],
        "deaths": "Defunciones registradas",
        "title": "Las pensiones reflejaron las muertes de 2021; los matrimonios y la electricidad, no",
        "sub": "Cada serie y las defunciones registradas (gris), promedio 2017–2019 = 100. "
               "Azul: control útil. Naranja: no útil.",
        "f17": "Exceso de muertes en Cuba, 2021–2025, según el método",
        "f17s": "Miles de muertes. Las barras son rangos del 90%.",
        "rows": ["Mejor rango: ambas\nreferencias combinadas", "Tasas de 2019\nconstantes",
                 "Alza de tasas previa\na 2020, continuada", "Solo muertes registradas,\ntasas de 2019",
                 "Tendencia mensual simple\n(baja: ignora la\nemigración)"],
    },
}


def proxies(lang: str) -> Path:
    t, s = T[lang], load()
    screen = json.loads((ARTIFACTS / "mortality_proxies.json").read_text("utf-8"))["screen"]
    d = s["registered_deaths"]
    d = 100 * d / d[list(REF)].mean()
    fig, axes = plt.subplots(2, 3, figsize=(12.6, 6.6), sharex=True, sharey=True)
    for i, (ax, key) in enumerate(zip(axes.flat, ORDER)):
        style_ax(ax)
        x = 100 * s[key] / s[key][list(REF)].mean()
        x = x[x.index >= 2013]
        dd = d[(d.index >= 2013) & (d.index <= 2025)]
        color = BLUE if screen[key]["usable_as_death_signal"] else ORANGE
        ax.axhline(100, color=BASE, lw=1, zorder=1)
        ax.plot(dd.index, dd, color=INK2, lw=1.6, alpha=0.65, zorder=2)
        ax.plot(x.index, x, color=color, lw=2.4, marker="o", ms=5,
                markeredgecolor="white", markeredgewidth=1, zorder=3)
        ax.set_title(t["names"][i], loc="left", fontsize=13, color=INK, pad=20)
        ax.text(0, 1.02, t["why"][i], transform=ax.transAxes, fontsize=11, color=SUB,
                va="bottom")
        ax.set_xlim(2012.6, 2025.6)
        ax.set_ylim(50, 185)
        ax.set_yticks([50, 100, 150])
        ax.set_xticks([2013, 2016, 2019, 2022, 2025])
        if i == 0:
            ax.annotate(t["deaths"], (2021, dd[2021]), xytext=(-6, 4),
                        textcoords="offset points", ha="right", fontsize=11, color=INK2)
    fig.suptitle(t["title"], x=0.012, y=0.995, ha="left", fontsize=16.5,
                 fontweight="bold", color=INK)
    fig.text(0.012, 0.93, t["sub"], fontsize=12, color=SUB, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.925), h_pad=1.6, w_pad=1.8)
    return save_ms(fig, NAMES[lang][0])


def methods(lang: str) -> Path:
    t = T[lang]
    am = json.loads((ARTIFACTS / "attributable_mortality.json").read_text("utf-8"))
    px = json.loads((ARTIFACTS / "mortality_proxies.json").read_text("utf-8"))
    c, w = am["combined_estimate"], "2021_2025"
    m = px["monthly_count_models"]
    rows = [c["cumulative"][w], am["cumulative_excess"][w], c["cumulative_if_trend"][w],
            {"median": am["registered_only_cumulative"][w]},
            {"median": sum(q["excess_2021_2025"] for q in m) / len(m),
             "p05": min(q["p05"] for q in m), "p95": max(q["p95"] for q in m)}]
    fig, ax = plt.subplots(figsize=(8.6, 4.7))
    style_ax(ax, grid="x")
    for i, r in enumerate(rows):
        y, first = len(rows) - 1 - i, i == 0
        color = BLUE if first else INK2
        if "p05" in r:
            ax.plot([r["p05"] / 1e3, r["p95"] / 1e3], [y, y], color=color,
                    lw=7 if first else 4.5, alpha=0.32, solid_capstyle="round", zorder=2)
            for k, ha, dx in (("p05", "right", -8), ("p95", "left", 8)):
                ax.annotate(f"{r[k] / 1e3:.0f}", (r[k] / 1e3, y), xytext=(dx, 0),
                            textcoords="offset points", ha=ha, va="center",
                            fontsize=11, color=INK2)
        ax.plot(r["median"] / 1e3, y, "o", color=color, ms=11 if first else 8,
                markeredgecolor="white", markeredgewidth=1.6, zorder=3)
        ax.annotate(f"{r['median'] / 1e3:.0f}", (r["median"] / 1e3, y), xytext=(0, 9),
                    textcoords="offset points", ha="center", fontsize=12.5,
                    fontweight="bold", color=INK)
    ax.set_yticks(range(len(rows))[::-1])
    ax.set_yticklabels(t["rows"], fontsize=11.5, color=INK)
    ax.set_ylim(-0.6, len(rows) - 0.4)
    ax.set_xlim(0, 200)
    ax.set_title(t["f17"], loc="left", color=INK, pad=24)
    ax.text(0, 1.025, t["f17s"], transform=ax.transAxes, fontsize=12, color=SUB, va="bottom")
    fig.tight_layout()
    return save_ms(fig, NAMES[lang][1])


def main() -> None:
    apply_style()
    for lang in ("en", "es"):
        print("wrote", proxies(lang))
        print("wrote", methods(lang))


if __name__ == "__main__":
    main()
