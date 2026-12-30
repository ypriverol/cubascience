#!/usr/bin/env python3
"""
Five images with one message each, all about the last five years, in English and
Spanish, for the two-page articles and for sharing. Every number comes from the artifacts and ONEI tables.

Outputs in figures/: i1_fall, i2_generation, i3_deaths, i4_births_deaths and
i5_one_in_four (.png), each with an _es version.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from constants import ARTIFACTS, FIGURES, get_claims  # noqa: E402
from model_population import P2020  # noqa: E402

INK, INK2, RED, LIGHT, SOFT = "#111827", "#4b5563", "#dc2626", "#d1d5db", "#f8b4b4"
NAVY = "#1e4e8c"
plt.rcParams.update({"font.family": ["Arial", "Helvetica Neue", "DejaVu Sans"],
                     "axes.spines.top": False, "axes.spines.right": False,
                     "axes.spines.left": False, "axes.spines.bottom": False})

NAMES = {"fall": ("i1_fall.png", "i1_fall_es.png"),
         "generation": ("i2_generation.png", "i2_generation_es.png"),
         "deaths": ("i3_deaths.png", "i3_deaths_es.png"),
         "births": ("i4_births_deaths.png", "i4_births_deaths_es.png"),
         "one_in_four": ("i5_one_in_four.png", "i5_one_in_four_es.png")}

PS = json.loads((ARTIFACTS / "population_scenarios.json").read_text(encoding="utf-8"))
AM = json.loads((ARTIFACTS / "attributable_mortality.json").read_text(encoding="utf-8"))
MP = json.loads((ARTIFACTS / "mortality_proxies.json").read_text(encoding="utf-8"))
VS = get_claims()["vital_series"]


def canvas(w, h, title, sub, foot, es, size=33):
    """White card: headline, one line of explanation, source at the bottom."""
    fig = plt.figure(figsize=(w, h), facecolor="white")
    fig.text(0.45 / w, 1 - 0.38 / h, title, fontsize=size, fontweight="bold", color=INK,
             va="top", linespacing=1.08)
    lines = title.count("\n") + 1
    fig.text(0.45 / w, 1 - (0.47 + lines * size * 1.14 / 72) / h, sub, fontsize=16.5,
             color=INK2, va="top", linespacing=1.25)
    fig.text(0.45 / w, 0.26 / h, foot, fontsize=12.5, color=INK2, va="bottom", linespacing=1.3)
    return fig


def save(fig, key, es):
    fig.savefig(FIGURES / NAMES[key][es], dpi=300, facecolor="white")
    plt.close(fig)


def fall(es):
    """Bars that hang from the end-2020 level: how much of the population is gone."""
    off, up = PS["scenarios"]["null"], PS["scenarios"]["upper"]
    lo, hi = (list(s["loss_since_end_2020_pct_by_year"].values()) for s in (off, up))
    n = lambda v: f"{v / 1e6:.1f}".replace(".", "," if es else ".")
    a, b = f"{lo[-1]:.0f}", f"{hi[-1]:.0f}"
    fig = canvas(14.4, 7.2,
                 f"Cuba perdió entre el {a}% y el {b}% de su gente en cinco años" if es else
                 f"Cuba lost {a}% to {b}% of its people in five years",
                 f"Caída acumulada de la población desde el final de 2020, cuando había {n(P2020)} millones de personas" if es else
                 f"Total fall in population since the end of 2020, when there were {n(P2020)} million people",
                 "Rojo: cifras del gobierno (ONEI). Rojo claro: hasta el escenario de mayor pérdida del estudio. "
                 "Datos: ONEI. github.com/ypriverol/cubascience\n"
                 "Desde 2021 la ONEI cuenta solo a quienes pasaron al menos 180 días del último año en Cuba: parte de la caída de 2021 puede ser de salidas anteriores." if es else
                 "Red: the government’s own figures (ONEI). Light red: up to the study’s highest-loss scenario. "
                 "Data: ONEI. github.com/ypriverol/cubascience\n"
                 "Since 2021 ONEI counts only people who spent at least 180 days of the last year in Cuba, so part of the 2021 fall may be earlier departures.", es,
                 size=33 if es else 37)
    ax = fig.add_axes([0.031, 0.125, 0.938, 0.665])
    for i, (v, w) in enumerate(zip(lo, hi)):
        last = i == len(lo) - 1
        ax.bar(i, -w, width=0.9, color=SOFT, lw=0)
        ax.bar(i, -v, width=0.9, color=RED, lw=0)
        ax.text(i, -v + 0.45, f"−{v:.0f}%", ha="center", va="bottom", color="white", fontweight="bold",
                fontsize=54 if last else 34 if i else 24)
        ax.text(i, 0.45, str(2021 + i), ha="center", va="bottom", fontsize=21, color=INK,
                fontweight="bold" if last else "normal")
    ax.text(4, -hi[-1] + 0.45, (f"hasta −{b}%" if es else f"up to −{b}%"), ha="center", va="bottom",
            color="#991b1b", fontsize=30, fontweight="bold")
    ax.plot([-0.45, 4.45], [0, 0], color=NAVY, lw=6, solid_capstyle="butt")
    loss = [n(s["loss_since_end_2020"]) for s in (off, up)]
    ax.text(-0.45, -13.2, f"{loss[0]} a {loss[1]} millones" if es else f"{loss[0]} to {loss[1]} million", color=RED,
            fontsize=46, fontweight="bold", va="top")
    ax.text(-0.45, -17.0, "de personas menos" if es else "fewer people", color=INK, fontsize=30, va="top")
    ax.set_xlim(-0.45, 4.45)
    ax.set_ylim(-21.5, 2.2)
    ax.set_xticks([])
    ax.set_yticks([])
    save(fig, "fall", es)


def generation(es):
    rows = MP["cohort_change_mid2020_mid2025"]
    fig = canvas(7.2, 7.2,
                 "Cuba pierde a sus\nadultos jóvenes" if es else "Cuba is losing its\nyoung adults",
                 "De cada 100 cubanos de cada edad, cuántos\ndesaparecieron del conteo oficial en cinco años" if es else
                 "Of every 100 Cubans of each age, how many\nvanished from the official count in five years",
                 "Mismos años de nacimiento, mediados de 2020 a mediados de 2025.\nEdad en 2025; incluye fallecidos. Desde 2021 la ONEI ya no cuenta\na quienes pasan más de medio año fuera. Datos: ONEI" if es else
                 "Same birth years, mid-2020 to mid-2025. Age in 2025; includes\ndeaths. Since 2021 ONEI leaves out people who spend more than\nhalf the year abroad. Data: ONEI", es)
    ax = fig.add_axes([0.175, 0.15, 0.735, 0.52])
    for k, r in enumerate(rows):
        gone = 100 * (1 - r["people_2025"] / r["people_2020"])
        hot = gone >= 20
        ax.barh(-k, gone, height=0.78, color=RED if hot else LIGHT, lw=0)
        ax.text(gone + 0.4, -k, f"{gone:.0f}", va="center", fontsize=20 if hot else 15,
                fontweight="bold", color=RED if hot else INK2)
        ax.text(-0.5, -k, r["age_2025"].replace("-", "–"), va="center", ha="right", fontsize=15.5,
                color=INK, fontweight="bold" if hot else "normal")
    ax.set_xlim(0, 26)
    ax.set_ylim(-len(rows) + 0.45, 0.55)
    ax.set_xticks([])
    ax.set_yticks([])
    save(fig, "generation", es)


def deaths(es):
    by = {r["year"]: r["excess_combined"]["median"] / 1e3 for r in AM["by_year"]}
    c = AM["combined_estimate"]["cumulative"]["2021_2025"]
    k3 = lambda v: f"{round(v, -3):,.0f}".replace(",", " " if es else ",")
    fig = canvas(7.2, 7.2,
                 f"Unas {k3(c['median'])} muertes\nmás de lo esperado" if es else f"About {k3(c['median'])} more\ndeaths than expected",
                 "Cada punto son 1000 personas. Comparado con\nlas tasas de muerte de antes de la crisis" if es else
                 "Each dot is 1,000 people. Compared with\ndeath rates before the crisis",
                 f"Total de 2021–2025; rango del 90%: de {k3(c['p05'])} a {k3(c['p95'])}.\nEstimación, no causas de muerte. Datos: ONEI, OMS" if es else
                 f"Total for 2021–2025; 90% range: {k3(c['p05'])} to {k3(c['p95'])}.\nAn estimate, not causes of death. Data: ONEI, WHO", es)
    ax = fig.add_axes([0.05, 0.125, 0.90, 0.545])
    wide, gap = 5, 1.25
    for i, y in enumerate(range(2021, 2026)):
        x0, m = i * (wide + gap), round(by[y])
        for d in range(m):
            ax.add_patch(Circle((x0 + d % wide + 0.5, d // wide + 0.5), 0.41, color=RED, lw=0))
        rows = -(-m // wide)
        ax.text(x0 + wide / 2, rows + 0.35, (f"{m} mil" if es else f"{m},000"), ha="center", va="bottom", fontsize=17.5,
                fontweight="bold", color=INK)
        ax.text(x0 + wide / 2, -0.4, str(y), ha="center", va="top", fontsize=17, color=INK2)
    ax.text(wide + 0.45, 11.9, "ola de COVID" if es else "COVID wave", fontsize=15.5, color=INK2, va="center")
    ax.set_xlim(-0.6, 5 * wide + 4 * gap + 0.6)
    ax.set_ylim(-1.7, 14.4)
    ax.set_aspect("equal", anchor="S")
    ax.set_xticks([])
    ax.set_yticks([])
    save(fig, "deaths", es)


def births(es):
    first = VS["years"].index(2020)
    y, b, d = VS["years"][first:], np.array(VS["births"][first:]) / 1e3, np.array(VS["deaths"][first:]) / 1e3
    assert 1.95 < d[-1] / b[-1] < 2.05
    fig = canvas(7.2, 7.2, "Dos muertes por\ncada nacimiento" if es else "Two deaths for\nevery birth",
                 "Nacimientos y muertes por año en Cuba,\nen miles" if es else "Births and deaths per year in Cuba,\nin thousands",
                 "Muertes registradas. El pico de 2021 es la ola de COVID.\nDatos: ONEI" if es else
                 "Registered deaths. The 2021 peak is the COVID wave.\nData: ONEI", es)
    ax = fig.add_axes([0.135, 0.165, 0.63, 0.505])
    ax.fill_between(y, b, d, where=d >= b, interpolate=True, color="#fde2e2", lw=0)
    for v, col, name in ((d, RED, "muertes" if es else "deaths"), (b, NAVY, "nacimientos" if es else "births")):
        ax.plot(y, v, color=col, lw=6, solid_capstyle="round", solid_joinstyle="round", clip_on=False)
        ax.text(2025.22, v[-1] + 1, f"{v[-1]:.0f}", fontsize=34, fontweight="bold", color=col, va="center")
        ax.text(2025.22, v[-1] - 13, name, fontsize=17, color=col, va="center")
    ax.text(2019.75, b[0] - 2.5, f"{b[0]:.0f}", fontsize=19, fontweight="bold", color=NAVY, va="center", ha="right")
    ax.text(2019.75, d[0] + 2.5, f"{d[0]:.0f}", fontsize=19, fontweight="bold", color=RED, va="center", ha="right")
    ax.set_xlim(2019.85, 2025.12)
    ax.set_ylim(46, 172)
    ax.set_yticks([])
    ax.set_xticks(range(2020, 2026))
    ax.tick_params(length=0, labelsize=16, labelcolor=INK2, pad=8)
    save(fig, "births", es)


def person(ax, x, y, col):
    """One figure in a cell 1 wide and 2 high."""
    ax.add_patch(Circle((x + 0.5, y + 1.57), 0.25, color=col, lw=0))
    ax.add_patch(FancyBboxPatch((x + 0.16, y + 0.2), 0.68, 1.02, boxstyle="round,pad=0,rounding_size=0.26",
                                color=col, lw=0))


def one_in_four(es):
    rows = [r for r in MP["cohort_change_mid2020_mid2025"] if r["age_2025"] in ("25-29", "30-34")]
    a, b, dead = (sum(r[k] for r in rows) for k in ("people_2020", "people_2025", "deaths"))
    gone = round(100 * (1 - b / a))
    assert gone == 24 and 100 * dead / a < 0.5
    fig = canvas(7.2, 7.2,
                 "Casi 1 de cada 4\njóvenes ya no está" if es else "Almost 1 in 4 young\nCubans is gone",
                 f"De cada 100 cubanos de 20 a 29 años en 2020,\n{gone} ya no estaban en el conteo oficial en 2025" if es else
                 f"Of every 100 Cubans aged 20 to 29 in 2020,\n{gone} were no longer in the official count in 2025",
                 "Mediados de 2020 a mediados de 2025. Menos de 1 de cada 100 murió;\ncasi todos los demás viven fuera. Algunos salieron antes de 2020:\nen 2021 la ONEI cambió a quién cuenta. Datos: ONEI" if es else
                 "Mid-2020 to mid-2025. Fewer than 1 in 100 died; nearly all the\nrest live abroad. Some left before 2020: in 2021 ONEI changed\nwho it counts. Data: ONEI", es, size=40)
    ax = fig.add_axes([0.05, 0.145, 0.90, 0.51])
    for k in range(100):
        person(ax, k % 20, 2 * (4 - k // 20), RED if k % 20 >= 20 - gone // 5 - (k // 20 < gone % 5) else NAVY)
    ax.set_xlim(0.1, 19.9)
    ax.set_ylim(0, 10)
    ax.set_aspect("equal", anchor="C")
    ax.set_xticks([])
    ax.set_yticks([])
    save(fig, "one_in_four", es)


def main() -> None:
    for es in (False, True):
        for draw in (fall, generation, deaths, births, one_in_four):
            draw(es)
    print("wrote", ", ".join(n for pair in NAMES.values() for n in pair))


if __name__ == "__main__":
    main()
