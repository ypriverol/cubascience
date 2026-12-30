#!/usr/bin/env python3
"""
Cuba's population by age group under each leader, 1950-2025, with the message on
the last five years.

Counts are age shares times ONEI's year-end population. Age shares come from UN
World Population Prospects 2024 for 1950-2005 and ONEI's mid-year tables from 2006;
a year end is the mean of the two mid-years around it. End-2020 and end-2025, the
two ends of the headline, use ONEI's own year-end tables.

The table gives the average change per year because the periods have very different
lengths. Ranges run from ONEI's figures to the highest-loss scenario. That scenario
gives totals only: here its extra emigrants are split by the age of the people who
left between 2020 and 2025, and its extra deaths by the age of registered deaths.

Outputs figures/i6_leaders.png, i6_leaders_es.png and artifacts/age_groups_by_leader.json.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import xlrd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from constants import ARTIFACTS, DATA, FIGURES  # noqa: E402
from mortality_proxies import cohort_change, emigrants_by_cohort  # noqa: E402

ONEI = DATA / "onei"
OUT = ARTIFACTS / "age_groups_by_leader.json"
FIGS = ("i6_leaders.png", "i6_leaders_es.png")
GROUPS = ("under_20", "20_49", "50_plus")
# Year ends that open and close each period: Fidel Castro 1 Jan 1959, end of the USSR
# Dec 1991, Raul Castro Feb 2008, Diaz-Canel Apr 2018.
CUT = (1950, 1958, 1991, 2007, 2017, 2025)


def _group(age: int) -> int:
    return 0 if age < 20 else 1 if age < 50 else 2


def _start(label) -> int:
    return int(re.match(r"\d+", str(label))[0])


def year_end_totals() -> dict[int, float]:
    """ONEI table 3.1 (calculated at 31 December), with the restated series from 2019."""
    sheet = xlrd.open_workbook(str(next(ONEI.glob("3.1p*.xls")))).sheet_by_index(0)
    out, inside = {}, False
    for r in range(sheet.nrows):
        row = [c for c in sheet.row_values(r) if c != ""]
        if row and isinstance(row[0], str):
            inside = row[0].startswith("Cálculos")
        elif inside and len(row) >= 2:
            out[int(row[0])] = row[1] / 1e6
    eff = pd.read_csv(ONEI / "effective_population_2019_2025.csv")
    out.update(zip(eff.year.astype(int), eff.end_year_population / 1e6))
    return out


def mid_year_shares() -> dict[int, np.ndarray]:
    """Share of each age group at mid-year in ONEI table 3.3, 2006-2025."""
    out = {}
    sheet = xlrd.open_workbook(str(next(ONEI.glob("3.3p*.xls")))).sheet_by_index(0)
    for c in range(sheet.ncols):
        m = re.search(r"año (\d{4})", str(sheet.cell_value(0, c)))
        if not m or int(m[1]) > 2020:
            continue
        v, seen = np.zeros(3), set()
        for r in range(5, sheet.nrows):
            label, x = str(sheet.cell_value(r, c)).strip().replace(".0", ""), sheet.cell_value(r, c + 1)
            # "65 y más" repeats the older groups as a subtotal
            if re.match(r"\d", label) and label not in seen and isinstance(x, float) and not label.startswith("65 y"):
                seen.add(label)
                v[_group(_start(label))] += x
        out[int(m[1])] = v
    eff = pd.read_csv(ONEI / "effective_midyear_population_by_age_2021_2025.csv")
    for y, d in eff.groupby("year"):
        out[int(y)] = np.array([d.total[d.age.map(_start).map(_group) == k].sum() for k in range(3)], float)
    return {y: v / v.sum() for y, v in out.items()}


def population() -> dict[int, np.ndarray]:
    """Year-end population in millions: under 20, 20-49, 50 and over, all ages."""
    total, mid = year_end_totals(), mid_year_shares()
    un = pd.read_csv(DATA / "un" / "wpp2024_cuba_age_groups.csv").set_index("year")[list(GROUPS)]
    un = un.div(un.sum(axis=1), axis=0)
    own = pd.read_csv(ONEI / "year_end_ages_2020_2025.csv").set_index("year")[list(GROUPS)] / 1e6
    known = sorted(total)
    out = {}
    for y in range(1950, 2026):
        if y in own.index:
            v = own.loc[y].to_numpy()
        else:
            share = (un.loc[y] + un.loc[y + 1]).to_numpy() / 2 if y < 2006 else (mid[y] + mid[y + 1]) / 2
            v = share * np.interp(y, known, [total[k] for k in known])
        out[y] = np.append(v, v.sum())
    return out


def scenario(pop: dict[int, np.ndarray]) -> tuple[np.ndarray, np.ndarray]:
    """(people abroad before 2022 but still counted, end-2025 population) in the highest-loss scenario."""
    left = np.zeros(3)
    for cohort, n in emigrants_by_cohort().items():
        # each cohort is placed at its age in mid-2025
        left[0 if cohort.startswith("born") else 2 if cohort == "60+" else _group(_start(cohort) + 5)] += n
    left /= left.sum()
    dead = np.zeros(3)
    for y, d in cohort_change()["D"].items():
        if y >= 2022:
            for g, n in d.items():
                dead[_group(_start(g))] += n
    dead /= dead.sum()
    s = json.loads((ARTIFACTS / "population_scenarios.json").read_text(encoding="utf-8"))["scenarios"]
    up, off = s["upper"]["components"], s["null"]["components"]
    early = up["residual_baseline_overstatement_U0"] / 1e6 * left
    more = lambda k: (up[k] - off[k]) / 1e6
    fewer = early + more("net_emigration_2022_2025") * left + more("natural_decrease") * dead
    four = lambda v: np.append(v, v.sum())
    return four(early), pop[2025] - four(fewer)


def why_20_49() -> dict[str, float]:
    """Parts of the official fall at ages 20-49, mid-2020 to mid-2025, in percent."""
    rows = cohort_change()["rows"]
    ages = [f"{a}-{a + 4}" for a in range(20, 50, 5)]
    was = sum(r["people_2020"] for r in rows if r["age_2020"] in ages)
    same = [r for r in rows if r["age_2025"] in ages]
    base, now, dead = (sum(r[k] for r in same) for k in ("people_2020", "people_2025", "deaths"))
    part = lambda v: round(100 * v / (was - now), 1)
    return {"emigration": part(base - dead - now), "ageing": part(was - base), "deaths": part(dead)}


def results() -> dict:
    pop = population()
    early, high = scenario(pop)
    names = GROUPS + ("all",)
    fall = lambda y: (100 * (pop[2025] / pop[y] - 1), 100 * (high / (pop[y] - early) - 1))
    per_year = lambda pct, n: 100 * ((1 + pct / 100) ** (1 / n) - 1)
    table = {}
    for a, b in zip(CUT, CUT[1:]):
        ends = fall(a) if b == 2025 else (100 * (pop[b] / pop[a] - 1),)
        table[f"{a + (a > 1950)}-{b}"] = {k: [round(float(per_year(e[i], b - a)), 4) for e in ends]
                                         for i, k in enumerate(names)}
    five = fall(2020)
    return {
        "unit": "percent; pairs run from ONEI's figures to the highest-loss scenario",
        "change_end_2020_to_end_2025": {k: [round(float(e[i]), 4) for e in five] for i, k in enumerate(names)},
        "average_change_per_year": table,
        "parts_of_the_fall_at_ages_20_49_mid2020_mid2025": why_20_49(),
    }


INK, INK2, RED, SOFT, NAVY = "#111827", "#4b5563", "#dc2626", "#f8b4b4", "#1e4e8c"
COL = ("#7c3aed", "#0284c7", "#9ca3af", NAVY)                 # under 20, 20-49, 50+, all ages
TXT = COL[:2] + ("#6b7280", NAVY)
W, H = 14.4, 10.5

EN = dict(
    dec=".", to=" to ", size=35,
    title="Cuba in five years: {a}–{b}% fewer adults aged 20–49",
    title2="In official figures, more than 70% of that fall is emigration; most of the rest is ageing",
    sub="Population by age group, 1950–2025, in millions. Red lines: the last five years in the government’s own figures (ONEI)\n"
        "Light red: up to the study’s highest-loss scenario",
    avg="Average change\nper year", since="In five years:",
    who=("Before\nCastro", "Fidel\nCastro", "Fidel Castro,\nafter the USSR", "Raúl\nCastro", "Miguel\nDíaz-Canel"),
    when=("1950–1958", "1959–1991", "1992–2007", "2008–2017", "2018–2025"),
    rows=("Under 20", "Aged 20–49", "Aged 50+", "All ages"),
    foot="Five years: end of 2020 to end of 2025. Changes include births, deaths, migration and people moving from one age group to the next. Since 2021 ONEI counts only\n"
         "people who spent at least 180 days of the last year in Cuba, so part of the 2021 fall may be earlier departures. The 70% compares mid-2020 with mid-2025.\n"
         "The highest-loss scenario is an assumption, not a measurement; its split by age is our own estimate. Raúl Castro was acting president from July 2006.\n"
         "No census since 2012. Sources: ONEI, yearbooks up to 2025 (totals; ages from 2006); UN WPP 2024 (ages, 1950–2005). github.com/ypriverol/cubascience")
ES = dict(
    dec=",", to=" a ", size=33.5,
    title="Cuba en cinco años: {a}–{b}% menos adultos de 20 a 49 años",
    title2="En cifras oficiales, más del 70% de esa caída es emigración; el resto es sobre todo envejecimiento",
    sub="Población por grupo de edad, 1950–2025, en millones. Líneas rojas: los últimos cinco años según el gobierno (ONEI)\n"
        "Rojo claro: hasta el escenario de mayor pérdida del estudio",
    avg="Cambio medio\npor año", since="En cinco años:",
    who=("Antes de\nCastro", "Fidel\nCastro", "Fidel Castro,\nsin la URSS", "Raúl\nCastro", "Miguel\nDíaz-Canel"),
    when=EN["when"],
    rows=("Menores de 20", "De 20 a 49", "De 50 o más", "Total"),
    foot="Cinco años: fin de 2020 a fin de 2025. Los cambios incluyen nacimientos, muertes, migración y el paso de un grupo de edad al siguiente. Desde 2021 la ONEI cuenta\n"
         "solo a quienes pasaron al menos 180 días del último año en Cuba: parte de la caída de 2021 puede ser de salidas anteriores. El 70% compara mediados de 2020 y de 2025.\n"
         "El escenario de mayor pérdida es un supuesto, no una medición; su reparto por edad es estimación propia. Raúl Castro fue presidente interino desde julio de 2006.\n"
         "Sin censo desde 2012. Fuentes: ONEI, anuarios hasta 2025 (totales; edades desde 2006); ONU, WPP 2024 (edades, 1950–2005). github.com/ypriverol/cubascience")


def lower_edge(pop: dict[int, np.ndarray], early: np.ndarray, high: np.ndarray, i: int) -> tuple:
    """Years and population (millions) of the highest-loss scenario; people already abroad are out from the start."""
    return [2020, 2021, 2025], [pop[2020][i] - early[i], pop[2021][i] - early[i], high[i]]


def draw(es: bool, res: dict, pop: dict[int, np.ndarray]) -> None:
    T = ES if es else EN
    names = GROUPS + ("all",)
    early, high = scenario(pop)
    five = [[res["change_end_2020_to_end_2025"][k][e] for k in names] for e in (0, 1)]
    plt.rcParams["font.family"] = ["Arial", "Helvetica Neue", "DejaVu Sans"]
    num = lambda v: f"{v:.1f}".replace(".", T["dec"])
    pct = lambda v: "0%" if abs(v) < 0.5 else f"{v:+.0f}%".replace("-", "−")
    fig = plt.figure(figsize=(W, H), facecolor="white")
    say = lambda x, y, s, **k: fig.text(x / W, 1 - y / H, s, **{"va": "top", "color": INK, **k})
    year = lambda v: "0" + T["dec"] + "0%" if abs(v) < 0.05 else f"{v:+.1f}%".replace("-", "−").replace(".", T["dec"])
    say(0.45, 0.36, T["title"].format(a=f"{-five[0][1]:.0f}", b=f"{-five[1][1]:.0f}"), fontsize=T["size"], fontweight="bold")
    say(0.45, 1.08, T["title2"], fontsize=19, fontweight="bold", color=RED)
    say(0.45, 1.50, T["sub"], fontsize=14.5, color=INK2, linespacing=1.3)

    left, right, top, base = 2.0, 11.95, 4.72, 9.05
    ax = fig.add_axes([left / W, 1 - base / H, (right - left) / W, (base - top) / H])
    ax.set_facecolor("none")
    ax.set_xlim(1950, 2025)
    ax.set_ylim(0, 12)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0, labelsize=14, labelcolor=INK2, pad=7)
    ax.set_xticks(range(1950, 2021, 10))
    ax.set_yticks((3, 6, 9))
    ax.axhline(0, color="#9ca3af", lw=1.2)
    ax.grid(axis="y", color="#e5e7eb", lw=0.9)
    ax.set_axisbelow(True)

    # one column per leader: name, years and change in that period
    px = lambda y: left + (y - 1950) * (right - left) / 75
    order = (3, 1, 0, 2)
    ys = [3.35 + 0.29 * k for k in range(4)]
    for k, (a, b) in enumerate(zip(CUT, CUT[1:])):
        x, last = px(a), k == 4
        wide = (W - 0.75 if last else px(b)) - x
        fig.add_artist(plt.Rectangle((x / W, 1 - base / H), (px(b) - x) / W, (base - 2.32) / H, lw=0, zorder=-2,
                                     fc="#fdf0f0" if last else ("#f3f6fa", "white")[k % 2]))
        if last:
            fig.add_artist(plt.Rectangle((x / W, 1 - top / H), wide / W, (top - 2.32) / H, lw=0, fc="#fdf0f0", zorder=-2))
        say(x + 0.09, 2.42, T["who"][k], fontsize=15.5, fontweight="bold", linespacing=1.12, color=RED if last else INK)
        say(x + 0.09, 2.98, T["when"][k], fontsize=13, color=INK2)
        cell = list(res["average_change_per_year"].values())[k]
        for i, y in zip(order, ys):
            say(x + 0.09, y, T["to"].join(year(v) for v in cell[names[i]]), fontsize=16, fontweight="bold", color=RED if last and cell[names[i]][0] < 0 else INK)
    for i, y in zip(order, ys):
        say(left - 0.12, y + 0.015, T["rows"][i], fontsize=14.5, ha="right", color=TXT[i], fontweight="bold")

    say(left - 0.12, 2.8, T["avg"], fontsize=13, ha="right", va="center", color=INK2, linespacing=1.15)
    recent = range(2020, 2026)
    before = range(1950, 2021)
    for i in range(4):
        lw = 5 if i == 3 else 4
        # lower edge: people living in Cuba in the scenario, so both the axis and the labels can be read from it
        bottom = np.interp(recent, *lower_edge(pop, early, high, i))
        ax.fill_between(recent, bottom, [pop[y][i] for y in recent], color=SOFT, lw=0, zorder=2)
        ax.plot(before, [pop[y][i] for y in before], color=COL[i], lw=lw, solid_capstyle="round", solid_joinstyle="round", zorder=3, clip_on=False)
        ax.plot(recent, [pop[y][i] for y in recent], color=RED, lw=lw + 0.5, solid_capstyle="round", solid_joinstyle="round", zorder=4, clip_on=False)
        mid = (1.55, 3.10, 4.65, 9.03)[i]                      # spread so the labels do not touch
        ax.annotate(T["rows"][i], (2025, mid), xytext=(14, 1), textcoords="offset points", fontsize=15.5, fontweight="bold", color=TXT[i], va="bottom",
                    annotation_clip=False)
        ax.annotate(pct(five[0][i]) + T["to"] + pct(five[1][i]), (2025, mid), xytext=(14, -1), textcoords="offset points", fontsize=16, fontweight="bold", color=RED,
                    va="top", annotation_clip=False)
    ax.annotate(T["since"], (2025, 10.35), xytext=(14, 0), textcoords="offset points", fontsize=14, color=INK2, va="center", annotation_clip=False)
    for i, ha, dy in ((0, "center", 0.28), (1, "center", 0.28), (3, "right", 0.28)):
        y = max(range(1950, 2026), key=lambda k: pop[k][i])
        ax.plot(y, pop[y][i], "o", ms=9, color=COL[i], mec="white", mew=1.6, zorder=5)
        ax.text(y, pop[y][i] + dy, f"{y}: {num(pop[y][i])} M", fontsize=13.5, color=INK, ha=ha, va="bottom")
    say(0.45, 9.48, T["foot"], fontsize=11.8, color=INK2, linespacing=1.3)
    fig.savefig(FIGURES / FIGS[es], dpi=300, facecolor="white")
    plt.close(fig)


def main() -> None:
    res = results()
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    pop = population()
    for es in (False, True):
        draw(es, res, pop)
    print("wrote", OUT.name, *FIGS)


if __name__ == "__main__":
    main()
