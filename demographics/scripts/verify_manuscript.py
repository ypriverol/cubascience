#!/usr/bin/env python3
"""
Gate the MANUSCRIPTS against the claim sheet and the artifacts.

Why this exists
---------------
Three rounds of review found the same class of defect and nothing else: the
manuscript quoting numbers the pipeline had already superseded. Each revision
fixed the instances and created new ones, because every headline figure was
hand-copied from an artifact into two LaTeX files. The drift was generative, so
patching instances could never converge.

`audit_claims.py` closed half the loop (claims.yaml vs artifacts). This closes
the other half: every headline numeral in main.tex must match the claim sheet,
and the two language versions must agree.

Three checks:
  1. HEADLINE   every registered quantity appears in EN and ES with the value
                the artifacts currently produce.
  2. PARITY     the two manuscripts contain the same multi-digit numerals
                (year tokens excepted -- Spanish absorbs them into sentence-final
                punctuation, which is a formatting artefact, not a claim).
  3. RETIRED    values the project has explicitly superseded must not reappear.

Exit 1 on any failure. Run it before every commit that touches a manuscript.
"""
from __future__ import annotations

import collections
import hashlib
import json
import re
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import model_population as mp  # noqa: E402
from constants import ARTIFACTS, DATA, ROOT, get_claims  # noqa: E402

MS = ROOT / "manuscript"
EN = MS / "en" / "latex" / "main.tex"
ES = MS / "es" / "latex" / "main.tex"
# The two-page articles; main.tex holds the full report behind them.
ARTICLES = {"EN article": MS / "en" / "latex" / "article.tex",
            "ES article": MS / "es" / "latex" / "article.tex"}
# Everything the README advertises as a public product. Retired values must not
# survive in any of them -- they contradicted the paper for three rounds because
# only the two main .tex files were ever checked.
COMPANIONS = [MS / "en" / "latex" / "supplement.tex",
              ROOT / "demographics.ipynb",
              # Added after round 5. Each of these shipped a retired value while
              # the gate reported clean, because the gate had never been pointed
              # at them. provenance.yaml still carried 8.59 and the 1.8-2.4
              # envelope; the READMEs and the generated .md manuscripts are
              # advertised products too.
              ROOT / "data" / "provenance.yaml",
              ROOT / "README.md",
              ROOT.parent / "README.md",
              MS / "en" / "cuba-depopulation-2021-2026.md",
              # Round 6: this path was wrong, and `if c.exists()` SKIPPED it
              # silently -- the gate reported 12 products scanned and the ES
              # markdown manuscript had never been checked once. Missing
              # companions now fail instead of vanishing.
              MS / "es" / "cuba-despoblacion-2021-2026.md"] + \
    sorted((ROOT / "infographic").rglob("*.html"))

# Round 6: retired values had migrated into the FIGURES, where no check looked.
# charts_publication.py hard-coded 22.7 and a [11.11, -2.01, -0.18, -0.33, 8.59]
# waterfall, so the shipped PDFs displayed values their own captions contradicted
# on the same page. The chart scripts draw the manuscript; they are companions.
CHART_SCRIPTS = sorted(p for p in (ROOT / "scripts").glob("*.py")
                       if p.name.startswith(("charts", "chart_", "ig_", "render_")))

# Values the project has retired. Any reappearance in a manuscript is drift.
RETIRED = {
    # Figures computed on the first published end-2021 stock (11,113,215), before
    # ONEI restated it to 10,885,341.
    "8.58": "central end-2025 population (now 8.86)",
    "8.59": "central end-2025 population (now 8.86)",
    "8.56": "central end-2025 population (now 8.86)",
    "8.29": "central end-2026 population (now 8.57)",
    "8.30": "central end-2026 population (now 8.57)",
    "8.27": "central end-2026 population (now 8.57)",
    "2.53": "central gap (now 2.02)",
    "2.52": "central gap (now 2.02)",
    "22.8": "central gap pct (now 18.6)",
    "22.7": "central gap pct (now 18.6)",
    "1.97": "envelope low (now 1.59)",
    "1.94": "envelope low (now 1.59)",
    "2.79": "envelope high (now 2.25)",
    "2.80": "envelope high (now 2.25)",
    # 17.8 is deliberately NOT listed: it is also the official 60+ share of 2010.
    "17.4": "envelope low pct (now 14.6)",
    "25.1": "envelope high pct (now 20.7)",
    "25.2": "envelope high pct (now 20.7)",
    "8.32": "upper end-2025 population (now 8.64)",
    "8.02": "envelope end-2026 low (now 8.33)",
    "8.84": "envelope end-2026 high (now 9.00)",
    "9.18": "conservative end-2025 population (now 9.30)",
    "1.80": "retired scenario A loss (now 1.59)",
    "2.19": "retired scenario B loss (now 2.02)",
    "2.41": "retired scenario C loss (now 2.25)",
    "9.16": "retired scenario A population (now 9.30)",
    "8.26": "retired scenario C population (now 8.64)",
    "8.96": "retired Model E headline",
    "1501706": "net emigration on the first published base (now 1,273,816)",
    "325233": "births 2022-2025 before the 2024 revision (now 325,217)",
    "71374": "births 2024 before revision (now 71,358)",
    # Excess mortality on projected ages, before ONEI published 2023-2025 ages.
    "28500": "excess 2025 (now 32,200)",
    "28.5k": "excess 2025 (now 32.2k)",
    "74900": "excess 2022-2025 (now 83,300)",
    "74.8k": "excess 2022-2025 (now 83.3k)",
    "50100": "excess 2024-2025 (now 55,700)",
    "50.1k": "excess 2024-2025 (now 55.7k)",
    "61900": "excess 2021 (now 62,400)",
    "22400": "ageing effect 2025 (now 17,600)",
    "19500": "size effect 2025 (now 18,300)",
    "19400": "size effect 2025 (now 18,300)",
    "19426": "size effect 2025 (now 18,302)",
    "112100": "expected deaths 2025 (now 108,400)",
    "112006": "expected deaths 2025 (now 108,400)",
    "1.215": "SMR 2025 (now 1.242)",
    "1.216": "SMR 2025 (now 1.242)",
}


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _tex(p: Path) -> str:
    """
    Strip comments: a retired value in a comment is not a claim.

    Python sources use `#`, and the chart scripts document WHY a value was
    retired -- without this, the gate fires on its own explanatory comments.
    """
    src = p.read_text(encoding="utf-8")
    if p.suffix == ".py":
        return re.sub(r"#.*", "", src)
    return re.sub(r"(?<!\\)%.*", "", src)


# ONEI table numbers are citations, not quantities. The two languages phrase
# repeated references differently ("ONEI 3.15 and 3.3 ... both ONEI 3.15 and 3.3"
# vs "los cuadros 3.15 y 3.3 ... ambos"), which is style, not a claim difference.
TABLE_REFS = {"3.1", "3.3", "3.7", "3.8", "3.12", "3.13", "3.15", "3.16", "3.17",
              "3.22"}


def _plain(text: str) -> str:
    """
    One spelling per number, so a retired value is found however it is written:
    28{,}500, 28\\,500, 28,500 and 28.5 mil / 28,5 mil all count as the same.
    """
    t = text.replace("\\,", "").replace("{,}", "")
    t = re.sub(r"(?<=\d)[\u2006\u2009\u202f\u00a0](?=\d{3}(?!\d))", "", t)  # thin spaces
    t = re.sub(r"(?<=\d),(?=\d{3}(?!\d))", "", t)          # 28,500
    t = re.sub(r"(?<=\d),(?=\d{1,2}(?!\d))", ".", t)       # 8,58 (Spanish decimal)
    return re.sub(r"(?<=\d) mil\b(?!l)", "k", t)


def _numerals(text: str) -> collections.Counter:
    t = text.replace("\\,", "").replace("{,}", "")
    # Strip a trailing period: Spanish sentence-final punctuation attaches to
    # the numeral ("800\,000." vs "800{,}000"), which is formatting, not a
    # different claim. This was the sole cause of the residual parity noise.
    toks = [x.rstrip(".") for x in re.findall(r"\d[\d.]*", t)]
    return collections.Counter(x for x in toks if x and x not in TABLE_REFS)


def _fmt(v: float, kind: str) -> list[str]:
    """The LaTeX spellings a value may legitimately take."""
    if kind == "millions":
        return [f"{v/1e6:.2f}"]
    if kind == "thousands_sep":
        n = int(round(v, -2))
        return [f"{n:,}".replace(",", "{,}"), f"{n:,}".replace(",", "\\,")]
    if kind == "exact_sep":
        n = f"{int(v):,}"
        return [n.replace(",", "{,}"), n.replace(",", "\\,")]
    if kind == "pct":
        return [f"{v:.1f}"]
    return [str(int(round(v)))]


def build_registry() -> list[dict]:
    """Headline quantities, resolved live from the artifacts."""
    ps = json.loads((ARTIFACTS / "population_scenarios.json").read_text(encoding="utf-8"))
    am = json.loads((ARTIFACTS / "attributable_mortality.json").read_text(encoding="utf-8"))
    sc, by = ps["scenarios"], {r["year"]: r for r in am["by_year"]}
    env = ps["envelope"]
    reg = [
        {"name": "central pop end-2025", "v": sc["central"]["pop_end_2025"], "kind": "millions"},
        {"name": "central pop end-2026", "v": sc["central"]["pop_end_2026"], "kind": "millions"},
        {"name": "central gap", "v": sc["central"]["gap_vs_official_2021"], "kind": "millions"},
        {"name": "conservative pop end-2025", "v": sc["conservative"]["pop_end_2025"], "kind": "millions"},
        {"name": "upper pop end-2025", "v": sc["upper"]["pop_end_2025"], "kind": "millions"},
        {"name": "null gap", "v": sc["null"]["gap_vs_official_2021"], "kind": "millions"},
        {"name": "envelope gap low", "v": env["gap_low_m"] * 1e6, "kind": "millions"},
        {"name": "envelope gap high", "v": env["gap_high_m"] * 1e6, "kind": "millions"},
        {"name": "central gap pct", "v": sc["central"]["gap_pct"], "kind": "pct"},
        {"name": "excess 2025", "v": by[2025]["excess_vs_2019_schedule"]["median"],
         "kind": "thousands_sep"},
        {"name": "ageing 2025", "v": by[2025]["ageing_effect_vs_2019"]["median"],
         "kind": "thousands_sep"},
        # Registered after round 5: this one drifted inside a single commit that
        # touched attributable_mortality.py without re-copying the manuscript
        # number, and no check looked at it.
        {"name": "size effect 2025", "v": abs(by[2025]["population_size_effect_vs_2019"]["median"]),
         "kind": "thousands_sep"},
        {"name": "excess 2022-25 p95", "v": am["cumulative_excess"]["2022_2025_post_covid"]["p95"],
         "kind": "thousands_sep"},
        {"name": "excess 2022-25 p05", "v": am["cumulative_excess"]["2022_2025_post_covid"]["p05"],
         "kind": "thousands_sep"},
        {"name": "excess 2025 p05", "v": by[2025]["excess_vs_2019_schedule"]["p05"],
         "kind": "thousands_sep"},
        {"name": "excess 2025 p95", "v": by[2025]["excess_vs_2019_schedule"]["p95"],
         "kind": "thousands_sep"},
        {"name": "excess 2022-25", "v": am["cumulative_excess"]["2022_2025_post_covid"]["median"],
         "kind": "thousands_sep"},
    ]
    combined = am["combined_estimate"]["cumulative"]
    for win, label in (("2021_2025", "combined 2021-25"),
                       ("2022_2025_post_covid", "combined 2022-25")):
        for q in ("p05", "median", "p95"):
            reg.append({"name": f"{label} {q}", "v": combined[win][q],
                        "kind": "thousands_sep"})
    reg.append({"name": "net emigration R", "v": ps["R_onei_net_emigration_2022_2025"],
                "kind": "exact_sep"})
    reg.append({"name": "base", "v": mp.P2021, "kind": "exact_sep"})
    return reg


def article_values() -> list[str]:
    """Every result printed in the two-page articles, as the artifacts give it."""
    ps = json.loads((ARTIFACTS / "population_scenarios.json").read_text(encoding="utf-8"))
    am = json.loads((ARTIFACTS / "attributable_mortality.json").read_text(encoding="utf-8"))
    mx = json.loads((ARTIFACTS / "mortality_proxies.json").read_text(encoding="utf-8"))
    by = {r["year"]: r for r in am["by_year"]}
    sc = [ps["scenarios"][k] for k in ("null", "conservative", "central", "upper")]
    row = lambda f: " & ".join(f(s) for s in sc)
    out = [row(lambda s: f"{s['U0'] / 1e3:.0f}"), row(lambda s: f"{s['M']:.2f}"),
           row(lambda s: f"{s['Dfac']:.2f}"), row(lambda s: f"{s['pop_end_2025'] / 1e6:.2f}"),
           row(lambda s: f"{s['loss_since_end_2020'] / 1e6:.2f}"),
           row(lambda s: f"{s['loss_since_end_2020_pct']:.1f}")]
    out += [f"{sc[k]['loss_since_end_2021_pct']:.1f}\\%" for k in (0, -1)]
    out.append(f"{ps['envelope']['loss_5y_pct_high_if_u0_left_in_2021']:.0f}\\%")
    # five-year totals, and the yearly and long-run changes in ONEI's own count
    off = pd.read_csv(DATA / "onei" / "effective_population_2019_2025.csv").set_index("year")
    vs = get_claims()["vital_series"]
    vital = {k: dict(zip(vs["years"], vs[k])) for k in ("births", "deaths")}
    stock, left = off.end_year_population, -off.net_external_migration
    share = [100 * (left[2021] + mp.R * s["M"]) / s["loss_since_end_2020"] for s in sc]
    out += [str(mp.P2020), str(int(left[2021])), str(int(left.loc[2021:2025].sum())),
            *(str(sum(v[y] for y in range(2021, 2026))) for v in vital.values()),
            *(f"{100 * (1 - stock[y] / stock[y - 1]):.1f}\\%" for y in (2022, 2025)),
            str(vital["births"][2020]),
            f"{100 * (1 - vital['births'][2025] / vital['births'][2020]):.0f}\\%",
            f"{min(share):.0f}\\%", f"{max(share):.0f}\\%"]
    hundred = lambda v: str(int(round(v, -2)))
    for win in ("2021_2025", "2022_2025_post_covid"):
        out += [hundred(am["combined_estimate"]["cumulative"][win][q]) for q in ("p05", "median", "p95")]
    out += [hundred(by[2025]["ageing_effect_vs_2019"]["median"]),
            str(int(round(by[2021]["excess_combined"]["median"], -3)))]
    rows = {r["age_2020"]: r for r in mx["cohort_change_mid2020_mid2025"]}
    for ages in (("20-24", "25-29"), ("45-49", "50-54", "55-59")):
        a, b = (sum(rows[g][k] for g in ages) for k in ("people_2020", "people_2025"))
        out.append(f"{100 * (1 - b / a):.0f}\\%")
    return out


def article_summary_values() -> list[str]:
    """The results the opening summary of each article must state itself."""
    ps = json.loads((ARTIFACTS / "population_scenarios.json").read_text(encoding="utf-8"))
    am = json.loads((ARTIFACTS / "attributable_mortality.json").read_text(encoding="utf-8"))
    off, up = ps["scenarios"]["null"], ps["scenarios"]["upper"]
    dead = am["combined_estimate"]["cumulative"]["2021_2025"]
    pair = lambda s: (f"{s['loss_since_end_2020'] / 1e6:.2f}",  # noqa: E731
                      f"{s['loss_since_end_2020_pct']:.1f}\\%")
    return [*pair(off), *pair(up),
            *(str(int(round(dead[q], -2))) for q in ("median", "p05", "p95"))]


def article_errors(label: str, text: str) -> list[str]:
    """
    Missing results, in the whole article and in its opening summary (all the
    text before the first section). A right number in the body does not excuse a
    wrong one in the summary, and the order must hold: official loss, highest
    loss, then deaths with their range.
    """
    txt = _plain(text)
    find = lambda v, t, at=0: re.compile(  # noqa: E731
        rf"(?<![\d.]){re.escape(v)}(?![\d])").search(t, at)
    errors = [f"{label}: {v} not found (artifact value)"
              for v in article_values() if not find(v, txt)]
    summary = txt.split("\\begin{document}")[-1].split("\\section{")[0]
    at = 0
    for v in article_summary_values():
        hit = find(v, summary, at)
        if hit:
            at = hit.end()
        else:
            errors.append(f"{label}: {v} missing or out of place in the opening "
                          f"summary (artifact value)")
    return errors


def main() -> int:
    if not EN.exists() or not ES.exists():
        print("manuscript sources missing", file=sys.stderr)
        return 1
    en, es = _tex(EN), _tex(ES)
    errors: list[str] = []

    # 1. HEADLINE -- existence AND placement.
    # An existence-only test let a wrong abstract value pass so long as the right
    # value survived anywhere else and both languages drifted together, which is
    # exactly what a careless global sync produces.
    abstracts = {}
    for lang, txt in (("EN", en), ("ES", es)):
        m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", txt, re.S)
        abstracts[lang] = m.group(1) if m else ""
    ABSTRACT_CRITICAL = {"central pop end-2025", "central gap", "central gap pct",
                         "excess 2025", "excess 2022-25",
                         "combined 2021-25 median"}
    for item in build_registry():
        forms = _fmt(item["v"], item["kind"])
        for lang, txt in (("EN", en), ("ES", es)):
            if not any(f in txt for f in forms):
                errors.append(
                    f"{lang}: '{item['name']}' = {forms[0]} "
                    f"not found in the manuscript (artifact value)")
            elif item["name"] in ABSTRACT_CRITICAL and abstracts[lang] and \
                    not any(f in abstracts[lang] for f in forms):
                errors.append(
                    f"{lang}: '{item['name']}' = {forms[0]} is in the body but "
                    f"NOT in the abstract (placement check)")

    # 2. PARITY -- year tokens excepted (Spanish punctuation absorbs them)
    ne, ns = _numerals(en), _numerals(es)
    years = {str(y) for y in range(1900, 2036)}
    for tok in sorted(set(ne) | set(ns)):
        if len(tok) < 4 or tok in years:
            continue
        if ne.get(tok, 0) != ns.get(tok, 0):
            errors.append(f"parity: '{tok}' appears {ne.get(tok,0)}x in EN, "
                          f"{ns.get(tok,0)}x in ES")

    # TWO-PAGE ARTICLES -- results against the artifacts, and EN against ES
    art = {k: _plain(_tex(p)) for k, p in ARTICLES.items()}
    for label, path in ARTICLES.items():
        errors += article_errors(label, _tex(path))
    body = [_numerals(t.split("\\begin{document}")[1]) for t in art.values()]
    errors += [f"article parity: '{t}' appears {body[0][t]}x in EN, {body[1][t]}x in ES"
               for t in sorted(set(body[0]) | set(body[1]))
               if body[0][t] != body[1][t]]

    # INFOGRAPHICS -- the gap to the official count includes people who had left
    # before end-2021, so each one must also state the loss since end-2021.
    env = json.loads((ARTIFACTS / "population_scenarios.json").read_text(encoding="utf-8"))["envelope"]
    want = [f"{env[a]:.{d}f}–{env[b]:.{d}f}" for a, b, d in
            (("gap_low_m", "gap_high_m", 2), ("loss_low_m", "loss_high_m", 2),
             ("loss_pct_low", "loss_pct_high", 1))]
    for page in sorted((ROOT / "infographic").rglob("*.html")):
        txt = _plain(page.read_text(encoding="utf-8"))
        errors += [f"{page.name}: range {w} not found (artifact value)" for w in want if w not in txt]

    # 3. RETIRED -- across the manuscripts AND every advertised companion product
    targets = [("EN", en), ("ES", es)] + [(k, _tex(p)) for k, p in ARTICLES.items()]
    for c in COMPANIONS + CHART_SCRIPTS:
        if not c.exists():
            errors.append(f"companion missing: {c} -- a listed product that does "
                          f"not exist is a broken path, not an absent check")
            continue
        try:
            targets.append((c.name, _tex(c)))
        except Exception as exc:
            errors.append(f"companion unreadable: {c} ({exc})")
    targets = [(label, _plain(txt)) for label, txt in targets]
    for bad, why in RETIRED.items():
        for label, txt in targets:
            if re.search(rf"(?<![\d.]){re.escape(bad)}(?![\d])", txt):
                errors.append(f"{label}: retired value {bad} reappeared -- {why}")

    if errors:
        print(f"MANUSCRIPT VERIFICATION FAILED ({len(errors)} issues):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    # 4. FIGURE FRESHNESS, by content rather than mtime.
    # The first version of this check compared mtimes. That is meaningless after
    # a clone or a rebase, both of which rewrite them -- a rebase made it flag
    # five current figures as stale. Instead figures/MANIFEST.json records, for
    # each figure, the hash of the figure AND of the script that produces it. A
    # script edited without regenerating its figures changes one hash and not the
    # other, which is exactly the defect that shipped an ES figure reading
    # "8,0-8,9 M" while the EN figure on the same paper said 8.0-8.7.
    man_f = ROOT / "figures" / "MANIFEST.json"
    if not man_f.exists():
        errors.append("figures/MANIFEST.json missing -- run scripts/figure_manifest.py")
    else:
        man = json.loads(man_f.read_text(encoding="utf-8"))
        for name, rec in sorted(man.items()):
            fig = ROOT / "figures" / name
            src = ROOT / "scripts" / rec["producer"]
            if not fig.exists():
                errors.append(f"figure {name} in the manifest but missing on disk")
                continue
            if not src.exists():
                continue
            if _sha(src) != rec["producer_sha"]:
                errors.append(
                    f"{rec['producer']} changed since {name} was generated -- "
                    f"re-run it and refresh figures/MANIFEST.json")
            elif _sha(fig) != rec["figure_sha"]:
                errors.append(
                    f"figure {name} was edited without its producer changing")

    if errors:
        print(f"MANUSCRIPT VERIFICATION FAILED ({len(errors)} issues):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(f"manuscript verification OK — {len(build_registry())} headline "
          f"quantities matched in both languages; two-page articles match "
          f"{len(article_values())} artifact values; numeral parity clean; "
          f"{len(COMPANIONS)} companion products and {len(CHART_SCRIPTS)} chart "
          f"scripts scanned for retired values")
    return 0


if __name__ == "__main__":
    sys.exit(main())
