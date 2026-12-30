# Estimating Cuba’s 2021–2026 population decline

Quantitative scenario audit of Cuba’s population loss between **end-2021 and end-2026**.

> **One base: the official end-2021 stock (10,885,341).** ONEI first published 11,113,215 and later
> lowered it by 227,874. The gap by end-2025 spans
> **1.59–2.25 M (14.6–20.7%)** across three assumption sets. A **null** scenario taking
> ONEI at face value gives 1.45 M and reproduces the official figure exactly.
>
> **Central scenario.** ≈**8.86 M** living at end-2025 against 9.43 M officially — a gap of
> **2.02 M (18.6%)**, of which **1.45 M is decline ONEI itself published** and **0.57 M is
> this paper's correction**. The 0.57 M is the actual claim. Emigration ≈**90%** of the gap.
>
> Point figures are closed-form arithmetic on three prior means; no parameter is informed
> by a likelihood, and the ranges are prior sensitivity ranges, not confidence intervals.
>
> **Excess mortality.** Age-standardised (`scripts/attributable_mortality.py`), on
> population by age observed for every year to 2025. Best single range, with both a flat and
> a rising counterfactual: **138.6k** excess deaths in 2021–2025 (90% range 104.0–172.0k),
> or 76.9k (48.3–103.6k) in 2022–2025. Against flat 2019 rates alone, 2025 has ≈**32.2k**
> (26.2–38.5k) and 2022–2025 ≈**83.3k** (60.7–107.0k), next to ≈**17.6k/year** explained by
> ageing. This is an association with the crisis period, not a cause-of-death attribution.
>
> **Checks on the death register** (`scripts/mortality_proxies.py`). Of six other official
> series, only two pension series track deaths. They show no sign of unregistered deaths in
> 2021–2022 and do **not** show the 2023–2024 rise, which rests on the register alone.
> Marriages, home electricity, hospital admissions and care-home places do not count deaths.
> No official count of empty homes, burials or cremations was found.
>
> **Model E is retired.** It was superseded by the age-standardised excess-mortality
> decomposition, which estimates the same quantity from observed age denominators.
> Its numeric results are not reproduced here: a retired headline that stays in a
> README gets quoted as current.
> Not preferred (different \(U_0\); ageing double-count risk). Details in the supplement.

The Monte Carlo window starts at **official end-2021** (10,885,341, restated), not 2019.
Pre-crisis 2019 rates still appear only as methodological baselines (age schedule, IMR rise).
Models A–D are **scenarios**, not identified estimators.

## Products

The article is two pages long, in English and in Spanish, with the same figures and
numbers. A full report in each language holds the methods, tables, checks and
limits behind it.

| Product | Lang | Audience | Path |
|---|---|---|---|
| **Two-page article** | EN | Everyone | [`cuba-depopulation-2021-2026.pdf`](manuscript/en/cuba-depopulation-2021-2026.pdf) (source: `manuscript/en/latex/article.tex`) |
| **Two-page article** | ES | Everyone | [`Cuba_despoblacion_2021-2026_manuscrito.pdf`](manuscript/es/Cuba_despoblacion_2021-2026_manuscrito.pdf) (source: `manuscript/es/latex/article.tex`) |
| Images to share | EN + ES | Social media, press | `figures/i1_fall`, `i2_generation`, `i3_deaths`, `i4_births_deaths`, `i5_one_in_four`, `i6_leaders`, `i7_crisis` (`.png`; Spanish: `_es.png`) |
| Full report | EN | Researchers | [`cuba-depopulation-2021-2026-full-report.pdf`](manuscript/en/cuba-depopulation-2021-2026-full-report.pdf) (source: `manuscript/en/latex/main.tex`) |
| Full report | ES | Researchers | [`Cuba_despoblacion_2021-2026_informe_completo.pdf`](manuscript/es/Cuba_despoblacion_2021-2026_informe_completo.pdf) (source: `manuscript/es/latex/main.tex`) |
| Supplement | EN | Researchers | [`cuba-depopulation-2021-2026-supplement.pdf`](manuscript/en/cuba-depopulation-2021-2026-supplement.pdf) (Model E; LE; provinces) |
| Full report as Markdown | EN + ES | Site | `manuscript/*/*.md` — **generated** from LaTeX, do not hand-edit |
| Social infographic | ES | Twitter / IG | [`infographic/`](infographic/) + `social_1x1.png`, `social_4x5.png` |
| Notebook companion | EN | Open science | [`demographics.ipynb`](demographics.ipynb) · [Pages](https://ypriverol.github.io/cubascience/demographics/) |

**Numbers source of truth:** [`data/claims.yaml`](data/claims.yaml)

Related bibliometrics study: [arXiv:2007.09638](https://arxiv.org/abs/2007.09638)

## Build the PDFs

```bash
cd manuscript/en/latex && latexmk -pdf article.tex main.tex supplement.tex
cp article.pdf ../cuba-depopulation-2021-2026.pdf
cp main.pdf ../cuba-depopulation-2021-2026-full-report.pdf
cp supplement.pdf ../cuba-depopulation-2021-2026-supplement.pdf

cd ../../es/latex && latexmk -pdf article.tex main.tex
cp article.pdf ../Cuba_despoblacion_2021-2026_manuscrito.pdf
cp main.pdf ../Cuba_despoblacion_2021-2026_informe_completo.pdf

# Web Markdown is derived from the LaTeX (needs pandoc):
python3 ../../../scripts/render_manuscript_md.py
```

## Regenerate models and charts (600 dpi manuscript PNGs; 400 dpi IG)

```bash
cd demographics
export MPLBACKEND=Agg
python3 scripts/model_population.py        # scenarios: null/conservative/central/upper
python3 scripts/attributable_mortality.py # ageing vs rate-deterioration decomposition
python3 scripts/age_standardised_mortality.py # WHO-standardised ASMR + SMR
python3 scripts/consistency_model.py       # 25 consistency tests
python3 scripts/charts_publication.py     # ES infographic + EN manuscript figures
python3 scripts/charts_manuscript_es.py   # ES manuscript figure set (f*_es.png)
python3 scripts/mortality_proxies.py      # six official series as checks on registered deaths
python3 scripts/charts_attributable.py    # f14 attributable mortality (EN + ES)
python3 scripts/charts_proxies.py         # f16 checks, f17 excess by method (EN + ES)
python3 scripts/charts_impact.py          # i1-i5, one message each (EN + ES)
python3 scripts/charts_leaders.py         # i6, age groups under each leader (EN + ES)
python3 scripts/charts_crisis.py          # i7, the humanitarian crisis in ten figures (EN + ES)
python3 scripts/charts_hsds.py            # Model E / HSDS figures (f12, f13)
python3 scripts/audit_claims.py           # claims.yaml vs script literals
python3 scripts/figure_manifest.py        # record which script drew each figure
python3 scripts/verify_manuscript.py      # articles, reports and infographics vs artifacts
```

Infographic panels: `infographic/ig_*.png` (6 charts, 400 dpi).  
Manuscript figures: `figures/f*.png` (English labels) and `figures/f*_es.png`
(Spanish labels), 600 dpi for the LaTeX papers.

Model E scripts: `scripts/hsds_*.py` (features → score → deaths → births → population).
Artifacts: `artifacts/model_e_summary.json`, `artifacts/hsds_scores.json`.

## Cite

> Pérez-Riverol, Y. (2026). *Estimating Cuba’s 2021–2026 population decline.* Preprint.
> PDF: `demographics/manuscript/en/cuba-depopulation-2021-2026.pdf`
> (+ full report and supplement). Zenodo DOI forthcoming.

## License

Content: **CC0 1.0** (see `LICENSE`). Code: repository license (CC0 1.0). ONEI tables: public official data.
