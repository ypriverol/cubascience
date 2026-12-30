#!/usr/bin/env python3
"""
One image on the humanitarian crisis, in English and Spanish: what had already
got worse by 2025, and the emergency of 2026.

The indicators are in data/crisis/crisis_indicators.csv, each with its source.
The fall in population and the excess deaths come from the model artifacts.

Outputs figures/i7_crisis.png and i7_crisis_es.png.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from charts_impact import AM, INK, INK2, NAVY, PS, RED, canvas, plt  # noqa: E402
from constants import DATA, FIGURES  # noqa: E402

FIGS = ("i7_crisis.png", "i7_crisis_es.png")


def numbers() -> dict:
    d = pd.read_csv(DATA / "crisis" / "crisis_indicators.csv").set_index("indicator")
    first, last = d.first_value, d.last_value
    change = lambda k: 100 * (last[k] / first[k] - 1)  # noqa: E731
    dead = AM["combined_estimate"]["cumulative"]["2021_2025"]
    loss = [PS["scenarios"][k]["loss_since_end_2020_pct"] for k in ("null", "upper")]
    return {"loss": [round(v) for v in loss],
            "gdp": round(last["gdp_change"]),
            "doctors": (round(change("doctors")), int(first["doctors"]), int(last["doctors"])),
            "surgery": (round(change("surgical_operations")),
                        first["surgical_operations"] / 1e6, last["surgical_operations"] / 1e6),
            "infant": (last["infant_mortality"] / first["infant_mortality"],
                       first["infant_mortality"], last["infant_mortality"]),
            "deaths": [round(dead[k], -3) for k in ("median", "p05", "p95")],
            "need": last["people_in_need"] / 1e6,
            "medicines": round(last["essential_medicines_unavailable"]),
            "water": last["water_cut_over_two_weeks"] / 1e6,
            "food": int(last["food_aid"]),
            "power": round(last["electricity_demand_unmet_record"])}


def cards(es: bool) -> tuple[list, list]:
    v = numbers()
    t = lambda x: f"{x:,.0f}".replace(",", "\u202f" if es else ",")  # noqa: E731
    c = lambda x, n=1: f"{x:.{n}f}".replace(".", "," if es else ".")  # noqa: E731
    doc, op, inf, dead = v["doctors"], v["surgery"], v["infant"], v["deaths"]
    assert 1.9 < inf[0] < 2.1  # drawn as "x2"
    if es:
        return ([(f"−{-doc[0]}%", f"de médicos, 2021–2025\nDe {t(doc[1])} a {t(doc[2])}"),
                 (f"−{-op[0]}%", f"de operaciones, 2019–2025\nDe {c(op[1])} a {c(op[2])} millones al año"),
                 ("×2", f"mortalidad infantil, 2019–2025\nDe {c(inf[1])} a {c(inf[2])} por cada mil nacidos"),
                 (t(dead[0]), f"muertes más de lo esperado, 2021–2025\n{t(dead[1])} a {t(dead[2])}, con la COVID de 2021"),
                 (f"−{-v['gdp']}%", "de la economía (PIB)\nEntre 2018 y 2025")],
                [(f"{c(v['need'])} millones", "de personas necesitan\nayuda humanitaria"),
                 (f"{v['medicines']}%", "de las medicinas esenciales\nno están disponibles"),
                 (f"{c(v['water'])} millones", "de personas, o más, con cortes de agua\nde más de dos semanas"),
                 (t(v["food"]), "personas con ayuda de alimentos, en nivel\nde hambre equivalente a la fase 4 de 5"),
                 (f"{v['power']}%", "de la demanda eléctrica sin cubrir\nen la peor hora (29 de julio)")])
    return ([(f"−{-doc[0]}%", f"doctors, 2021–2025\nFrom {t(doc[1])} to {t(doc[2])}"),
             (f"−{-op[0]}%", f"operations, 2019–2025\nFrom {c(op[1])} to {c(op[2])} million a year"),
             ("×2", f"infant mortality, 2019–2025\nFrom {c(inf[1])} to {c(inf[2])} per 1,000 births"),
             (t(dead[0]), f"more deaths than expected, 2021–2025\n{t(dead[1])} to {t(dead[2])}, with COVID in 2021"),
             (f"−{-v['gdp']}%", "economy (GDP)\nBetween 2018 and 2025")],
            [(f"{c(v['need'])} million", "people need\nhumanitarian aid"),
             (f"{v['medicines']}%", "of essential medicines\nare unavailable"),
             (f"{c(v['water'])} million", "people, or more, with water cuts\nof over two weeks"),
             (t(v["food"]), "people on food aid, at a hunger level\nequivalent to phase 4 of 5"),
             (f"{v['power']}%", "of electricity demand unmet\nat the worst hour (29 July)")])


def draw(es: bool) -> None:
    a, b = numbers()["loss"]
    fig = canvas(12, 15,
                 f"Cuba en crisis humanitaria: perdió\nentre el {a}% y el {b}% de su gente\nen cinco años" if es else
                 f"Cuba’s humanitarian crisis:\n{a}% to {b}% of its people gone\nin five years",
                 "El deterioro empezó antes de 2026, y este año la emergencia es mayor" if es else
                 "The decline began before 2026, and this year the emergency is worse",
                 "Datos: Ministerio de Salud Pública de Cuba (médicos, operaciones, mortalidad infantil); ONU, 15 de diciembre de 2026\n"
                 "(PIB, ayuda, medicinas, agua, alimentos); Unión Eléctrica, vía EFE (electricidad). Población, fin de 2020 a fin de 2025: 16% según\n"
                 "la ONEI, 21% en el escenario de mayor pérdida del estudio. Muertes: estimación propia. github.com/ypriverol/cubascience" if es else
                 "Data: Cuba’s Ministry of Public Health (doctors, operations, infant mortality); UN, 15 December 2026 (GDP, aid, medicines,\n"
                 "water, food); Unión Eléctrica, via EFE (electricity). Population, end of 2020 to end of 2025: 16% in ONEI’s figures, 21% in the\n"
                 "study’s highest-loss scenario. Deaths: own estimate. github.com/ypriverol/cubascience", es, size=43)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 15)
    ax.axis("off")
    top, step = 11.15, 1.93
    heads = (("Hasta 2025", "Este año, 2026") if es else ("By 2025", "This year, 2026"))
    for x, head, color, items in zip((0.45, 6.25), heads, (NAVY, RED), cards(es)):
        ax.plot([x, x + 5.3], [top + 0.02] * 2, color=color, lw=5, solid_capstyle="butt")
        ax.text(x, top + 0.17, head, fontsize=25, fontweight="bold", color=color, va="bottom")
        for i, (big, small) in enumerate(items):
            y = top - 0.24 - i * step
            ax.text(x, y, big, fontsize=54, fontweight="bold", color=color, va="top")
            ax.text(x, y - 0.8, small, fontsize=20, color=INK, va="top", linespacing=1.2)
            if i:
                ax.plot([x, x + 5.3], [y + 0.17] * 2, color="#e5e7eb", lw=1.4)
    fig.savefig(FIGURES / FIGS[es], dpi=270, facecolor="white")
    plt.close(fig)


def main() -> None:
    for es in (False, True):
        draw(es)
    print("wrote", *FIGS)


if __name__ == "__main__":
    main()
