> **Auto-generated** from `latex/main.tex` by `scripts/render_manuscript_md.py`. Do not edit by hand; changes are lost.
> Full report. PDF: `cuba-depopulation-2021-2026-full-report.pdf`; two-page article: `cuba-depopulation-2021-2026.pdf`.
> Preprint; not peer reviewed. Code and data: <https://github.com/ypriverol/cubascience> (`demographics/`).

# Scenario audit of Cuba’s 2021–2026 population decline

Yasset Pérez-Riverol\
*Independent researcher*\
`ypriverol@gmail.com`

Full report behind the two-page article · Preprint · 30 December 2026\
Scenario ensembles, an infant-mortality consistency check,\
an excess-mortality decomposition, and triangulation of independent registers\
Supplementary figures (life expectancy; provinces):\
`cuba-depopulation-2021-2026-supplement.pdf`

## Abstract

**Background.** Cuba is losing population at one of the fastest peacetime rates in the Western Hemisphere. No census has been completed since 2012. The national statistics office (ONEI) cut its published headcount by more than one million in 2024, and later lowered its own end-2021 figure by 227,874. End-2025 published levels still span roughly 8.0–11.0 million. This paper audits the 2021–2025 headcount decline with transparent scenario ensembles, decomposes migration versus internal demographic change, and reports an end-2026 scenario continuation.

**Methods.** We solve the demographic accounting identity under three scenarios—floor, central, upper—each specified by three numbers: the end-2021 roll overstatement that ONEI has not yet corrected, a multiplier on ONEI net emigration, and residual death under-registration. Point figures are closed form and exact by linearity; a reduced Monte Carlo reports prior sensitivity ranges only. No parameter is informed by a likelihood, so these are scenario values, not estimates, and the ranges are not confidence intervals. All results are stated against a single base, the official end-2021 stock as ONEI now publishes it. External registers are used as ceilings or soft corroboration; the central scenario is never treated as external validation of itself. Separately, we decompose the change in annual deaths since 2019 by indirect age standardisation, splitting it into a population-size term, an ageing term, and a residual rate term reported as excess deaths relative to the 2019 age-specific schedule. We combine two counterfactuals, flat 2019 rates and Cuba’s own pre-crisis trend, in one range, and we test the death register against six other official series.

**Results.** Against the official end-2021 stock of 10.89 million, the gap by end-2025 spans **1.59–2.25 million** (**14.6–20.7%**) across three assumption sets; a null scenario taking ONEI at face value gives 1.45 million, exactly and by construction, and is reported with them. The central scenario puts the living population at **8.86 million** at end-2025, a gap of **2.02 million** (18.6%). ONEI itself has published 1.45 million of that decline; the other **0.57 million** is this paper’s added correction and its actual claim. About **90%** of the gap is emigration. The end-2026 continuation places the central scenario near **8.57 million**. Cuba registered 27,100 more deaths in 2025 than in 2019, or some 31,300 more once estimated unregistered deaths are added, although the population shrank. Measured against 2019 age-specific rates, an older population added about **17,600** deaths a year, a smaller one removed about 18,300, and about **32,200** (90% range 26,200–38,500) were excess. Over 2022–2025, after the pandemic wave, that excess is **83,300** (60,700–107,000). Mortality was already rising slowly before the crisis, and part of the excess may continue that rise. With both counterfactuals combined, the excess is **138,600** deaths (104,000–172,000) over 2021–2025 and 76,900 (48,300–103,600) over 2022–2025. Only two of the six other series work as a check on deaths, both from the pension system. They show no sign of unregistered deaths in 2021–2022, but they do not show the rise in deaths of 2023–2024, which therefore rests on the death register alone. Marriages, home electricity use, hospital admissions and care-home places follow other causes and do not count deaths.

**Conclusions.** Depopulation is predominantly migratory in the headcount, reinforced by collapsing births, elevated mortality, and accelerated ageing. Against the official 2021 stock the end-2026 gap is about one in five. Mortality is a small share of headcount loss but a large absolute toll: most of the upward pressure on deaths is not explained by ageing, and it is still rising.

**Keywords:** Cuba; demography; emigration; natural decrease; infant mortality; fertility; ageing; statistical data quality.

# Introduction

Counting Cubans has become contested. The last completed census was in 2012; the census planned for 2022 has been repeatedly postponed and is now promised for 2026 (ONEI 2022). Without a census, published population depends on projections and a lagging migration register (Preston et al. 2001; United Nations, Department of Economic and Social Affairs, Population Division 2024). In July 2024, ONEI reported an “effective population” of 10,055,968 at end-2023 (about one million below prior published levels), then 9,748,007 (end-2024) and 9,434,593 (end-2025) (ONEI 2024, 2025b). Its 2025 yearbook also restates the earlier years: the end-2021 population, first published as 11,113,215, is now 10,885,341 (ONEI 2026). This paper uses the restated series throughout.

Three incompatible series coexist (Figure <a href="#fig:pop" data-reference-type="ref" data-reference="fig:pop">9</a>): the United Nations World Population Prospects path near 10.9 million (still assuming net emigration of order $`2\times10^4`$ per year) (United Nations, Department of Economic and Social Affairs, Population Division 2024; Economic Commission for Latin America and the Caribbean (ECLAC) 2023); ONEI’s revised official series (9.43 million at end-2025); and independent studies placing the living population nearer 8.0–8.6 million (Albizu-Campos Espiñeira 2025, 2024). Almost three million people separate the extremes. This paper presents a scenario audit of the 2021–2025 headcount decline with transparent prior ensembles, decomposes migratory and internal components, compares official migration accounting with destination registers, and reports an end-2026 scenario continuation.

Cuba’s fertility transition was already among Latin America’s earliest and deepest (Díaz-Briquets and Pérez 1982; Hollerbach et al. 1984; Díaz-Briquets 2014), so below-replacement fertility is not new. What is new is the *speed* of headcount loss under combined emigration and natural decrease, in a regional context where Latin America and the Caribbean still grow overall (Economic Commission for Latin America and the Caribbean (ECLAC) 2023; United Nations, Department of Economic and Social Affairs, Population Division 2024). Comparable peacetime contractions elsewhere have been driven primarily by emigration; Venezuela is the nearest regional parallel. We use it only as qualitative context: the magnitudes in Table <a href="#tab:hist" data-reference-type="ref" data-reference="tab:hist">7</a> are not on a like-for-like basis with ours, and no Venezuelan figure enters any calculation in this paper.

**Central thesis.** The headcount loss is mostly emigration, but a second “internal” engine (birth decline, excess mortality, and ageing) would sustain contraction even if emigration slowed (Lee and Mason 2014; Lesthaeghe 2010). The two engines are not independent: selective exit of working-age adults and women of reproductive age causes much of the fertility decline, so many “births that do not occur” are a delayed migratory effect (Bongaarts and Sobotka 2012; Díaz-Briquets 2014).

# Methods

The balancing equation is the standard demographic accounting identity (Preston et al. 2001). Registered ONEI aggregates over 2022–2025 are fixed anchors (ONEI 2026): births $`B^{\mathrm{reg}}=325{,}217`$, deaths $`D^{\mathrm{reg}}=502{,}149`$, and identity-consistent net emigration $`R=1{,}273{,}816`$. Births, and deaths for 2023–2025, are in table 3.13 of ONEI’s 2025 yearbook. Deaths for 2022 are the total of its table of deaths by age (3.15), 120,098; table 3.13 of the 2025 yearbook prints 120,108. $`R`$ equals the sum of the yearly net external migration in its table 3.21. Cuba’s submission to the World Health Organization reproduces the 2021–2023 death totals within 30 deaths (World Health Organization 2026). All of these sources depend on the same state register, so they cannot reveal an error they share. Official end-2021 population is $`P^{\mathrm{off}}_{2021}=10{,}885{,}341`$. Each Monte Carlo draw samples latent corrections and applies
``` math
\begin{align}
P_{2021} &= P^{\mathrm{off}}_{2021} - U_0, \\
D &= D^{\mathrm{reg}}\,D_{\mathrm{fac}} \;\;(+\;\text{optional epidemic pulse in B/C}), \\
M_{\mathrm{net}} &= R\,M, \\
\Delta &= (D - B) + M_{\mathrm{net}}, \\
P_{2025} &= P_{2021} - \Delta,
\end{align}
```
where $`U_0`$ is the end-2021 overstatement that remains after ONEI’s restatement (people already effectively abroad but still on the roll), $`M\ge 1`$ scales ONEI net emigration, and $`D_{\mathrm{fac}}\ge 1`$ scales registered deaths. Loss is reported on a single base: the *official* end-2021 stock. The gap it defines has three additive parts: remaining overstatement $`U_0`$, net emigration $`R\,M`$, and natural decrease.

ONEI has already removed 227,874 people from its end-2021 stock. Our prior on overstatement, $`U_0^{\ast}`$, was set against the first published stock, so subtracting all of it from the restated stock would remove the same people twice. We subtract only the part that exceeds ONEI’s own correction,
``` math
\begin{equation}
U_0=\max\left(U_0^{\ast}-227{,}874,\;0\right).
\end{equation}
```
In the central scenario its mean is 0.116 million.

Each scenario is three numbers, and the point figure is the arithmetic above evaluated at their means (for $`U_0`$, the exact mean of the truncated term). This is exact because the identity is linear in all three. The closed form and a Monte Carlo over the same margins agree to within a thousand people (989 in the upper scenario). The Monte Carlo ($`N=2\times10^5`$, independent margins) is used only to report a within-scenario band, which is a *prior-predictive* spread under fixed Beta margins, not sampling error. The **across-scenario envelope** is the primary uncertainty statement (Pérez-Riverol 2026a, 2026b).

We define three scenarios. **Conservative** adds a modest correction. It is *not* an ONEI-consistent lower bound: its mean $`M`$ is 1.089, i.e. 9% more emigration than ONEI reports. The zero-correction case is the null scenario. **Central** raises the migration prior above ONEI and caps residual death under-registration at 9%—just above the 7.5% by which the first reported 2022 total exceeded the final one, a cut that was never explained. **Upper** defines the top of the envelope. Two other prior sets have been retired: a crisis-adjusted variant landed within 0.02 million of the central scenario—the same scenario with different dials—and a vital-reconstruction companion built on a hand-weighted deterioration index has been superseded by the attributable-mortality decomposition below, which estimates the same quantity from observed age-specific data rather than from a dimensionless score. These are **scenarios** (prior narratives), not identified estimators of a unique living population. The remaining $`U_0`$ and $`M>1`$ can still describe the same people, namely emigrants the register has not yet removed. They should be read together, as one correction to the register, and we always report the floor beside the central path.

| Symbol | Margin | Interpretation |
|:---|:---|:---|
| $`U_0^{\ast}`$ | $`700{,}000\times\mathrm{Beta}(2.0,2.4)`$ | Overstatement of the first published end-2021 stock; only the part above 227,874 is subtracted |
| $`M`$ | $`1+0.72\times\mathrm{Beta}(2.2,2.4)`$ | Multiplier on ONEI net emigration $`R`$ |
| $`D_{\mathrm{fac}}`$ | $`1+0.09\times\mathrm{Beta}(1.8,3.2)`$ | Residual death under-registration (at-home elderly channel) |

<a id="tab:priors"></a>Central-scenario specification. Three margins, no dependence structure. Beta scales: $`U_0^{\ast}\in[0,700{,}000]`$, $`M\in[1,1.72]`$, $`D_{\mathrm{fac}}\in[1,1.09]`$. Birth noise independent $`B=B^{\mathrm{reg}}\mathcal{N}(1,0.01^2)`$. The point figure uses the prior means of these three margins.

Infant mortality rose from 5.0 to 9.9 per thousand live births (2019–2025), a $`\sim`$<!-- -->98% increase in the *rate*. Both values come from the health ministry’s yearbook (Ministerio de Salud Pública 2026). Most of that is the denominator: infant *deaths* rose from 552 to 674, about 22%, while live births fell 38%. The count is also volatile: 754 in 2021 and 508 in 2024. Both figures matter and only reporting the rate overstates the signal. Infant deaths are comparatively hard to hide (hospital occurrence; international scrutiny), so the infant rate is often treated as a high-integrity sentinel of health-system *stress*. One caveat tempers that: there is a literature questioning late-fetal/early-neonatal classification at the viability margin in Cuba (Berdine et al. 2018), so part of any rise may be relaxation of classification practice rather than deterioration. Over the same period the registered crude death rate rose from 9.7 to 14.2 per thousand ($`\sim`$<!-- -->46%). Both moved sharply upward together, which is what a deteriorating system with an intact death register looks like; a register concealing deaths at scale would show the sentinel rising while all-cause mortality stayed flat. Residual under-registration in the central scenario is accordingly limited to a small at-home elderly channel (central $`\sim`$<!-- -->3%, cap 9%) (Pérez-Riverol 2026b). The pension series below give a separate check on that range.

Mortality is a separate estimand from the headcount, answering a separate question: how much of the rise in deaths is explained by the resident population being older, and how much is not? A crude-rate baseline cannot answer this, because it charges the entire ageing shift—from 20.4% aged 60+ in 2019 to 26.7% in 2025—to the crisis. We therefore use indirect age standardisation (Preston et al. 2001).

Let $`m^{2019}_a`$ be age-specific death rates in 2019 over the groups $`a\in\{0\text{--}14,\,15\text{--}59,\,60\text{--}64,\,65\text{--}74,\,75\text{--}84,\,85+\}`$. Deaths come from ONEI table 3.15, which stops at an open 70+ group. We add its 65–69 group to that one, and split the resulting 65+ total with the shares in Cuba’s submission to the World Health Organization, which reports five-year ages above 70 as well (World Health Organization 2026). Population is ONEI’s mid-year table by age (3.3). Splitting the older ages matters. The 1960s birth cohort is now entering at 60–64, so that group rose from 25.7% of the 60+ population in 2019 to 31.4% in 2025, and in 2019 the death rate was six times higher at 85+ than at 65–74. A single open-ended group would misread a change in composition as a change in mortality. Expected deaths in year $`t`$ under an unchanged 2019 health system are $`E_t=\sum_a m^{2019}_a P_{a,t}`$, and the change in annual deaths since 2019 decomposes exactly into
``` math
\begin{align}
\text{size} &= (P_t-P_{2019})\,\mathrm{CDR}_{2019}/1000, \\
\text{ageing} &= \textstyle\sum_a m^{2019}_a (P_{a,t}-P_{a,2019})/1000 - \text{size}, \\
\text{rate} &= D_t\,D_{\mathrm{fac}} - E_t,
\end{align}
```
with $`D_t D_{\mathrm{fac}} - E_{\mathrm{ref}} = \text{size}+\text{ageing}+\text{rate}`$, where $`E_{\mathrm{ref}}=\sum_a \tilde m_a P_{a,2019}`$ applies the same perturbed schedule to the 2019 structure. Against the *registered* 2019 count the identity does not close per draw—the schedule noise does not cancel, leaving a $`\pm`$<!-- -->5,000 spread in 2025—which is why the reference is $`E_{\mathrm{ref}}`$ and not $`D_{2019}`$. This is a Kitagawa-type decomposition applied to a death *count* rather than to a crude-rate difference; the size term is the count analogue of holding exposure fixed (Kitagawa 1955). The rate term is *excess deaths relative to the 2019 age-specific schedule*. We deliberately do not call it “attributable to health-system deterioration”. The same formula applied to 2021 returns $`\sim`$<!-- -->62,400, which is a pandemic, not a health system; a residual against a fixed schedule absorbs pandemic and post-acute mortality, coding drift, mortality displacement, health-selective emigration, and denominator error without discriminating among them. Attribution would require an identified exposure, cause-of-death evidence consistent with the mechanism, and quantitative exclusion of competitors—none of which we have.

Population by age is *observed* for every year from 2019 to 2025, in the restated tables from 2021 on; only 2026 is projected, one year ahead. On the central-scenario path we also remove the extra emigrants that scenario assumes, 8% of them aged 60 or over (an expert prior, not a measurement). This makes the decomposition less sensitive to the population dispute than a crude rate, because 82% of Cuban deaths in 2019 occurred at ages 60+ while about 77% of emigrants are aged 15–59. In 2025, $`E_t`$ differs by 2,600 deaths (2.4%) between the official and central-scenario paths, against 5,100 for a crude 2019 rate, so standardisation removes about half of the denominator sensitivity and not all of it. Setting the 8% share to 0 or 16% moves the 2025 excess by about 700 deaths and the 2022–2025 total by about 2,100. The 2026 projection moves each five-year age group forward by one year and removes deaths by age and elderly emigrants. Run in the same way from each of the years 2021 to 2024, it overshoots the observed 60+ population by 0.1–1.0%, always in the same direction. We give it a 1% error, and note that too many elderly raises $`E_t`$, so the 2026 excess is more likely understated than overstated. We propagate five sources of uncertainty over $`N=2\times10^5`$ draws: 2% noise on the 2019 schedule; a 1.5% error on the 60+ count from 2021, because the tables are observed but come from the register whose reliability is in question; a 2% error on the total population; the central-scenario $`D_{\mathrm{fac}}`$ prior for unregistered deaths; and a 50/50 mixture over the official and central-scenario population paths. Systematic parameters are drawn once and reused in every year, so cumulative windows propagate correlated rather than independent error. The identity above closes exactly in every draw (maximum residual $`<10^{-10}`$) because the $`E_{\mathrm{ref}}`$ reference uses the same perturbed rates as the target year. Because $`D_{\mathrm{fac}}`$ is shared with the central scenario, the excess estimate and the headcount scenario are not independent. One further choice must be stated: $`D_{\mathrm{fac}}`$ lifts the target years but not the 2019 anchor, so it enters as a *deterioration in registration completeness since 2019* rather than as a constant level. That is the reading we intend—a crisis-induced at-home elderly channel that did not exist in 2019 genuinely produces excess deaths—but it raises the result. Applying $`D_{\mathrm{fac}}`$ to 2019 as well gives 28,700 for 2025, about 11% lower. **Counterfactual.** Holding 2019 rates flat is an assumption, and Cuba’s age-adjusted mortality was already rising before the crisis. We measure that rise as registered over expected deaths in each year 2006–2019, using 2017–2019 rates and the same six age groups, and fit it in three ways: over 2006–2019; over 2006–2019 with a level shift in 2013, where the population tables have a break; and over 2013–2019. The *combined estimate* gives one half of the weight to flat 2019 rates and one half to a continued trend, with the three fits in equal parts and each with its own estimation error. These weights are our judgement, so we also report the result under each counterfactual alone.

**Other official series.** The death register belongs to the same state whose population figures had to be restated. We therefore looked for official series that other offices collect for other purposes: new survivor pensions (widows, orphans and parents), pensions that ended (last year’s pensioners plus new awards minus this year’s pensioners), marriages, residential electricity use, hospital admissions, and residents of homes for the elderly (ONEI 2026, 2025a; Ministerio de Salud Pública 2026). We use a series as a check on deaths only if it passes two tests that it could fail. First, up to 2019 its ratio to registered deaths must stay close to its own straight trend (standard deviation of 5% or less), with a correlation of at least 0.7. Second, it must show the 2021 pandemic wave, which the register itself recorded, at between half and twice the registered size. These limits are working choices, not a published standard. As a further comparison we fit a linear trend with calendar-month effects to monthly deaths up to 2019, the approach of Karlinsky and Kobak (2021). Three more series test the population instead of the deaths: the electoral roll, school enrolment at ages 6–11, and residential electricity accounts. We found no official count of empty homes, burials, cremations or coffins.

Published population levels are grouped by information content (Figure <a href="#fig:tri" data-reference-type="ref" data-reference="fig:tri">8</a>). Ceilings that do not purge emigrants include the UN World Population Prospects, the MINSAP denominator, and the electoral roll (soft upper bounds only). The official ONEI revised headcount is 9.43 M at end-2025. Exit-correcting or independent constructs include housing$`\times`$occupancy ($`\sim`$<!-- -->8.7 M; fragile occupancy scalar) and Albizu-Campos 2023/2024 (8.0–8.6 M; methods that share migration-critique assumptions with this paper). The central scenario (8.86 M) is the study estimand and is *not* external validation of itself. The exit-correcting sources lie near 8.0–8.7 million, so the central scenario is above all of them and below the official figure.

The settled-concept destination floor (Table <a href="#tab:bridge" data-reference-type="ref" data-reference="tab:bridge">2</a>) comprises United States $`\sim`$<!-- -->800,000 (administrative/CBP-pipeline statuses, *not* ACS stock), non-U.S. total $`\sim`$<!-- -->250,000 (Spain $`\sim`$<!-- -->135,000 + Uruguay $`\sim`$<!-- -->35,000 + rest $`\sim`$<!-- -->80,000), and floor $`\sim`$<!-- -->1.05 million (Pérez-Riverol 2026d). Pew Research Center (2023) is cited for ACS-based context on the settled Cuban-origin population only; it is a different concept from the administrative statuses above and is not the source of the $`\sim`$<!-- -->800,000. ACS Cuban-born stock rose by only $`\sim`$<!-- -->335,000 from 2019–2024—a lower stock-change floor that must not be silently equated with the 800,000 administrative figure. Encounter counts and nationality applications are separate concepts and are never added into the settled floor (U.S. Customs and Border Protection 2024).

| Concept | Approx. count | Role |
|:---|---:|:---|
| Settled destinations floor (US admin + non-US) | 1.05 M | Lower bound (settled concept) |
| U.S. ACS Cuban-born rise 2019–24 (not settled) | $`\sim`$<!-- -->0.34 M | Stock-change floor; do not add |
| Unquantified gap toward ONEI $`R`$ | $`\to\sim`$<!-- -->1.3 M | Residual, not validated persons |
| ONEI identity-consistent net $`R`$ (2022–25) | 1.27 M | Official flow, restated series |
| Albizu-Campos–type net | $`\sim`$<!-- -->1.8 M | Independent upper narrative |
| Central-scenario mean $`R\times M`$ | $`\sim`$<!-- -->1.7 M | Prior-driven scenario engine |
| U.S. encounters 2022–2024 (not settled) | $`\sim`$<!-- -->0.85 M | Events; do not add to floor |
| Spain nationality applications | $`\sim`$<!-- -->0.30 M | Many applicants still in Cuba |

<a id="tab:bridge"></a>Bridge from settled destination floor toward scenario migration engines. No row is ledger-like. The floor is the most evidence-proximate, but it is assembled by the authors from approximate destination totals (US $`\sim`$<!-- -->800,000 administrative settled status, Spain $`\sim`$<!-- -->135,000 padrón, Uruguay $`\sim`$<!-- -->35,000 residences, rest of world $`\sim`$<!-- -->80,000) rather than taken from a single published table; the constituent figures are rounded and their retrieval dates are recorded in the repository. Later rows are residuals or priors.

Destination data do *not* identify the central scenario’s $`\sim`$<!-- -->1.7 million net emigration; they support a large floor and leave the 1.05$`\to`$<!-- -->1.7 path as soft gap-filling plus a migration prior. If true net emigration were nearer 1.3 than 1.7 million, living population would sit toward $`\sim`$<!-- -->9.3 rather than $`\sim`$<!-- -->8.9 million; cumulative loss would remain large and emigration would still dominate absolute loss under every scenario in Table <a href="#tab:models" data-reference-type="ref" data-reference="tab:models">6</a>. Conditional on end-2025 draws, the end-2026 scenario continuation uses births centered at 65,682 ($`\mathcal{N}`$ noise 3%), deaths centered at $`1.04\times 136{,}214`$ times the same $`D_{\mathrm{fac}}`$, and a three-regime net emigration mixture with probabilities $`(0.35,0.35,0.30)`$ on centers $`(150{,}000,\;210{,}000,\;300{,}000)`$ plus 15% log-scale noise. The $`\sim`$<!-- -->4% death lift and regime weights are scenario assumptions, not a validated forecast. Paths to $`\sim`$<!-- -->7.4 million by 2030 in Figure <a href="#fig:pop" data-reference-type="ref" data-reference="fig:pop">9</a> are **illustrative trend scenarios** (visually the post-2026 segment); they are not probabilistic forecasts.

# Results

<table id="tab:headline">
<caption>Headline quantities by claim. Bands are 90% prior-predictive under the stated margins, not sampling error. “Scenario” marks a quantity that depends on an assumption rather than an observation.</caption>
<thead>
<tr>
<th style="text-align: left;">Claim</th>
<th style="text-align: left;">Quantity</th>
<th style="text-align: right;">Value</th>
<th style="text-align: left;">Status</th>
</tr>
</thead>
<tbody>
<tr>
<td colspan="4" style="text-align: left;"><em>Migration</em></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Settled destination floor, author-assembled</td>
<td style="text-align: right;">1.05 M</td>
<td style="text-align: left;">lower bound</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">ONEI identity-consistent net, 2022–25</td>
<td style="text-align: right;">1.27 M</td>
<td style="text-align: left;">official</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Central-scenario migration engine</td>
<td style="text-align: right;"><span class="math inline">∼</span>1.7 M</td>
<td style="text-align: left;">prior</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Emigration share of the 2022–25 flow (central)</td>
<td style="text-align: right;"><span class="math inline">∼</span>90%</td>
<td style="text-align: left;">scenario</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">ONEI net migration, 2021 / 2022, restated</td>
<td style="text-align: right;"><span class="math inline">−</span>227<span>,</span>675 / <span class="math inline">−</span>431<span>,</span>913</td>
<td style="text-align: left;">official</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">as first published</td>
<td style="text-align: right;"><span class="math inline">+</span>169 / <span class="math inline">+</span>991</td>
<td style="text-align: left;">superseded</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">US-recorded Cuban encounters, 2021 / 2022</td>
<td style="text-align: right;">54<span>,</span>818 / <span class="math inline">∼</span>313<span>,</span>500</td>
<td style="text-align: left;">compiled</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">High-severity consistency failures</td>
<td style="text-align: right;">2 of 25</td>
<td style="text-align: left;">audit</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">resting on ONEI’s tables alone</td>
<td style="text-align: right;">0 of 25</td>
<td style="text-align: left;">audit</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Mortality against the 2019 age-specific schedule</em></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Registered deaths, 2025</td>
<td style="text-align: right;">136<span>,</span>214</td>
<td style="text-align: left;">official</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">including estimated unregistered (<span class="math inline">×<em>D</em><sub>fac</sub></span>)</td>
<td style="text-align: right;">140<span>,</span>400</td>
<td style="text-align: left;">scenario value</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Expected at 2019 rates, 2025 age structure</td>
<td style="text-align: right;">108<span>,</span>400</td>
<td style="text-align: left;">derived</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Excess vs 2019 schedule, 2025</td>
<td style="text-align: right;">32<span>,</span>200 [26<span>,</span>200–38<span>,</span>500]</td>
<td style="text-align: left;">scenario value</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Excess vs 2019 schedule, 2022–2025</td>
<td style="text-align: right;">83<span>,</span>300 [60<span>,</span>700–107<span>,</span>000]</td>
<td style="text-align: left;">scenario value</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">under single alternative counterfactuals</td>
<td style="text-align: right;">63<span>,</span>700–101<span>,</span>900</td>
<td style="text-align: left;">sensitivity</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">on the pre-revision 2022 total</td>
<td style="text-align: right;"><span class="math inline">∼</span>92<span>,</span>200</td>
<td style="text-align: left;">sensitivity</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Combined estimate, 2021–2025</td>
<td style="text-align: right;">138<span>,</span>600 [104<span>,</span>000–172<span>,</span>000]</td>
<td style="text-align: left;">scenario value</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Combined estimate, 2022–2025</td>
<td style="text-align: right;">76<span>,</span>900 [48<span>,</span>300–103<span>,</span>600]</td>
<td style="text-align: left;">scenario value</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Registered deaths only, flat rates, 2021–2025</td>
<td style="text-align: right;">120<span>,</span>500</td>
<td style="text-align: left;">derived</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Explained by ageing alone, 2025</td>
<td style="text-align: right;">17<span>,</span>600</td>
<td style="text-align: left;">derived</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Population-size effect, 2025</td>
<td style="text-align: right;"><span class="math inline">−</span>18<span>,</span>300</td>
<td style="text-align: left;">scenario value</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Standardised mortality ratio vs 2019, 2025 (registered)</td>
<td style="text-align: right;">1.242</td>
<td style="text-align: left;">derived</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Age-structure share of crude rate, 2019 / 2025</td>
<td style="text-align: right;">44.9% / 53.4%</td>
<td style="text-align: left;">derived</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">2022 register removal</td>
<td style="text-align: right;">8<span>,</span>951 (7.5% of the final total)</td>
<td style="text-align: left;">reported</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Projected population</em></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Gap vs official 2021, across assumption sets</td>
<td style="text-align: right;">1.59–2.25 M</td>
<td style="text-align: left;">scenario span</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">of which ONEI’s own published decline</td>
<td style="text-align: right;">1.45 M</td>
<td style="text-align: left;">official</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">this paper’s added correction (central)</td>
<td style="text-align: right;">0.57 M</td>
<td style="text-align: left;">scenario value</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Living population end-2025 (central)</td>
<td style="text-align: right;">8.86 M</td>
<td style="text-align: left;">scenario</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Gap, central scenario</td>
<td style="text-align: right;">2.02 M (18.6%)</td>
<td style="text-align: left;">scenario</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">against the first published 2021 stock</td>
<td style="text-align: right;">2.25 M (20.2%)</td>
<td style="text-align: left;">for comparison</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">ONEI official end-2025</td>
<td style="text-align: right;">9.43 M</td>
<td style="text-align: left;">official</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Loss from end-2020 to end-2025, official</td>
<td style="text-align: right;">1.75 M (15.6%)</td>
<td style="text-align: left;">official</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">across assumption sets</td>
<td style="text-align: right;">1.87–2.32 M (16.8–21.2%)</td>
<td style="text-align: left;">scenario span</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">highest, if all of <span class="math inline"><em>U</em><sub>0</sub></span> left during 2021</td>
<td style="text-align: right;"><span class="math inline">∼</span>23%</td>
<td style="text-align: left;">bound</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Living population end-2026 (central)</td>
<td style="text-align: right;">8.57 M</td>
<td style="text-align: left;">scenario</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Emigration share incl. pre-2021 backlog (central)</td>
<td style="text-align: right;"><span class="math inline">∼</span>90%</td>
<td style="text-align: left;">scenario</td>
</tr>
</tbody>
</table>

## Migration

Between the settled floor and ONEI’s $`\sim`$<!-- -->1.3 million there is an unquantified residual; the central scenario’s $`\sim`$<!-- -->1.7 million is a prior on $`R`$, not destination evidence. If true net is nearer 1.3 than 1.7 million, living population sits toward the high end of our band ($`\sim`$<!-- -->9.3 rather than 8.9 M).

ONEI first published figures that contradicted the destination registers, and has since restated them (Figure <a href="#fig:mig" data-reference-type="ref" data-reference="fig:mig">1</a>). For 2021 and 2022 it first declared net *arrivals* of $`+`$<!-- -->169 and $`+`$<!-- -->991, while the United States alone recorded 54,818 and roughly 313,500 Cuban *encounters* in those calendar years (U.S. Customs and Border Protection 2024). Encounters count events, not unique settled persons, and this paper never adds them into the settled floor. The restated series gives net emigration of 227,675 and 431,913 for the same two years (ONEI 2026). The exodus had been missing from the first published figures.

A systematic pass over the published series (`scripts/consistency_model.py`) returns 25 tests, of which 2 fail at high severity, and neither rests on ONEI’s tables alone. The first finds a 7.5% spread across three 2022 death totals (129,049, 120,098 and 120,108), but the first figure is press-reported; the two official totals differ by ten deaths. The second finds that 2024 net emigration (251,221) falls below a multi-destination floor of 400,000. We assembled that floor from approximate destination totals and hold no single published source for it, so this is a question about 2024 and not a demonstrated error. On the restated series the accounting identity closes within 30 people in every year. The first published series showed a single-year drop of 1,033,543 in 2023 against a natural decrease of 27,347, more than double any documented annual outflow. It was a backlog booked as one year’s flow, and the restated series spreads it over 2021–2023. The published 2023 crude death rate of 11.5 per thousand, which did not fit the first series, fits the restated mid-year population within 4,000 people.

Three other official series test the restated population. The first two are compared with the population at the end of the year. The electoral roll was 95.0% of the population aged 16 and over in 2012–2013 and 93.1% in 2017–2018; for 2022–2023 it is 93.7% on the restated population but 88.0% on the first published one. Enrolment at ages 6–11 is 98.4–99.7% of the restated population of that age in the school years from 2021 to 2024, against 96.6% and 95.7% on the first published population for the first two. People per residential electricity account fell from 2.77 in 2019 to 2.50 in 2024, equal to about 150,000–390,000 homes’ worth of missing people. This is a sign of emigration, not a count of empty homes. The first two checks favour the restated official series and the smaller gaps in our scenario range: the extra emigration in the central scenario may be too high. They are not proof, because both registers are official and may themselves keep people who have left.

Cause-specific standardisation is possible for 2021–2023, using Cuba’s own ICD-10 submission to WHO over ONEI’s restated population by age, and we report it because it constrains the reading above more than it supports it. Cuban crude rates run about twice their age-standardised values, so comparisons of Cuban crude rates against regional age-standardised rates—common in public commentary—overstate Cuba’s position roughly twofold. Cuba’s own standardised rates for 2022 are 88.5 per 100,000 for ischaemic heart disease and 51.2 for cerebrovascular disease. We deliberately do *not* form a ratio against regional comparators: the figures usually quoted (of order 105 and 34) are not reproducible from any source we hold, and the WHO raw files contain no Latin American country with both post-2020 deaths and post-2020 population, so the comparison cannot currently be made on a like-for-like basis in either direction. Between 2021 and 2022 *every* standardised cause fell—all causes by 27%, respiratory by 56%, circulatory by 23%, ischaemic heart by 25%, cerebrovascular by 13%, diabetes by 35% and neoplasms by 5%—because 2021 is a pandemic peak. In 2023 all causes fell by a further 1%. A window that starts at a pandemic peak is uninformative about the 2024–2025 deterioration. We therefore draw no inference from the individual cause movements in either direction. One diagnostic does survive, with a scope limit that matters: ill-defined causes (R00–R99) hold at 0.86–0.98% across 2021–2023 (World Health Organization 2026), which is evidence against certification deterioration *in those years*. No cause data exist for 2024–2025, where the excess is concentrated, so coding drift in exactly the years that drive the headline remains untested. Cause-specific work cannot extend past 2023 because Cuba’s submission to WHO stops there, which is also why no cause enters the excess estimate.

About **77%** of emigrants are aged 15–59 and the median leaver is about 30 years old (Figure <a href="#fig:mig" data-reference-type="ref" data-reference="fig:mig">1</a>); both are expert priors synthesised from the Albizu-Campos reports rather than measurements, as is the 8% elderly share. ONEI’s restated tables allow a check. Population by age, births and deaths by age between mid-2020 and mid-2025 imply that 10.9% of net emigrants left before age 15, 78.7% at ages 15–59 and 10.4% at 60 or over, close to the 15/77/8 split used here. The 2020 table still counts some people who were already abroad, because ONEI changed its residence rule in 2021, so part of these departures may be older. Among those remaining, the official share aged 60+ is 26.7% at end-2025 (ONEI table 3.12; median age $`\sim`$<!-- -->45). On the central scenario’s smaller stock it would be about 28%. Exit hollows the centre of the pyramid and removes those who would have children (Coleman 2006; Lee and Mason 2014). The flow is majority female (Albizu-Campos Espiñeira 2025) and concentrated at working ages (Figure <a href="#fig:mig" data-reference-type="ref" data-reference="fig:mig">1</a>). Subnational outflow is uneven: ONEI-reported Havana net emigration is about **$`-`$<!-- -->33 per 1,000** in 2025 (provincial ranks more reliable than levels if national migration accounting is biased; map in the supplement). Selectivity of exit and the ageing it produces are two views of the same process (Figure <a href="#fig:mig" data-reference-type="ref" data-reference="fig:mig">1</a>).

<figure id="fig:mig" data-latex-placement="!htbp">
<img src="../../figures/f15_migracion.png" />
<figcaption>The migration claim, in three panels. Left: age composition of emigrants against remaining residents—the exodus is selective. Centre: net emigration in ONEI’s restated series against Cubans the United States recorded arriving; ONEI first published net <em>arrivals</em> for 2021 and 2022. Right: the bridge from an author-assembled settled floor to the central scenario’s migration engine. The first bar is the most evidence-proximate but is not a single published ledger. The working-age hollowing in the left panel is what drives the ageing term in Figure <a href="#fig:attrib" data-reference-type="ref" data-reference="fig:attrib">5</a>.</figcaption>
</figure>

## Internal demographic engine and excess mortality

Reducing the crisis to emigration alone is incomplete: emigration can reverse, but missing births and an aged residual population cannot. A useful distinction is **realized loss** (exit-dominated) versus **future inertia** (natural decrease increasingly important). In 2019 the natural balance was still slightly positive ($`+`$<!-- -->636); in 2025 deaths exceeded births by **68,150** (68,064 births versus 136,214 deaths; Figure <a href="#fig:scissors" data-reference-type="ref" data-reference="fig:scissors">2</a>). That 2025 deficit matches the 2021 COVID peak without a pandemic: natural decrease is now structural. The total fertility rate fell to 1.29 children per woman in 2025, the lowest since 1958 and well below replacement (2.1) (Díaz-Briquets 2014; Bongaarts and Sobotka 2012; Lesthaeghe 2010). Emigration removes young women (majority-female flow) and those who remain defer births under scarcity. Births fell 38% (from $`\sim`$<!-- -->110,000 in 2019 to 68,000 in 2025). A back-of-envelope split into “half fewer women / half lower TFR” is *illustrative only*: ONEI TFR denominators may themselves be inflated by absent women, which would overstate the rate half; a formal exposure–ASFR decomposition is not claimed here. The official share aged 60+ moves from 20.4% (2019) to 26.7% (2025), and an earlier official projection reaches 33% by 2035 (ONEI 2025b; Lee and Mason 2014). Under a smaller, youth-depleted stock the elderly share would be higher; any later figures in companion graphics are **illustrative sketches**, not cohort-component estimates. Median age reached **45** years in 2025 on official reporting (Figure <a href="#fig:aging" data-reference-type="ref" data-reference="fig:aging">3</a>).

<figure id="fig:internal" data-latex-placement="!htbp">
<figure id="fig:scissors">
<img src="../../figures/f2_tijera.png" />
<figcaption>Births versus deaths (“scissors”): deaths roughly double births by 2025.</figcaption>
</figure>
<figure id="fig:aging">
<img src="../../figures/f4_envejece.png" />
<figcaption>Accelerated ageing as working-age adults leave (official structure).</figcaption>
</figure>
<figcaption>Internal demographic engine: natural decrease and accelerated ageing.</figcaption>
</figure>

Official life expectancy at birth peaked in 2011–13 (78.5 years) and fell to 77.7 in 2018–20; an independent 2021 estimate places it near 71 years (Albizu-Campos Espiñeira 2023). That figure is the lowest of his 2021 variants—he also reports 73.14 excluding COVID-19 deaths, and 73.90 for women—so it should be read as the low end of his own range, not as a consensus. A widely quoted 73.7 for Cuba in 2021 comes from a different source, the UNDP Human Development Report, not from this author. The long-run Cuban series is analysed in Brønnum-Hansen et al. (2023), which covers 1955–2020 and does not extend to 2021. That decline is large relative to COVID-era international losses (Aburto et al. 2022; Msemburi et al. 2023); LE re-expresses mortality rather than independently corroborating the central scenario (series in the supplement). Infant deaths rose from 461 (2018) to 754 (2021) and were 674 in 2025; the rate reached 9.9 per thousand in 2025 ($`+`$<!-- -->98% since 2019).

The mortality decomposition answers the ageing-versus-collapse question directly (Figure <a href="#fig:attrib" data-reference-type="ref" data-reference="fig:attrib">5</a>). Cuba registered 136,214 deaths in 2025 against 109,080 in 2019—27,134 more, or some 31,300 once estimated unregistered deaths are added. Over the same span the official population fell by 1.76 million, and the central scenario’s by 2.33 million. The 60+ population meanwhile rose from 2.31 million in 2019 to 2.51 million in 2025, both observed. Three terms account for the rise in deaths (medians are not additive, so they do not sum exactly). A smaller population should have reduced annual deaths by about **18,300**; ageing added about **17,600**; and the residual excess against the 2019 schedule is about **32,200** per year (90% range 26,200–38,500), or $`\sim`$<!-- -->335 per 100,000 on the official stock. The effects of ageing and of a smaller population nearly cancel, so the excess is about as large as the observed rise. Of the two upward terms, ageing is 35% and the excess 65%. Direct standardisation gives the same picture: the age-standardised rate rose from 536.2 to 661.3 per 100,000 between 2019 and 2025 ($`+`$<!-- -->23%), about half of the 46% rise in the crude rate.

The time profile separates two distinct episodes. Excess deaths against the 2019 schedule were about 5,200 in 2020, peaked at $`\sim`$<!-- -->62,400 in the 2021 COVID-19 wave, fell back to $`\sim`$<!-- -->14,800 (2022) and $`\sim`$<!-- -->12,700 (2023), and then rose to $`\sim`$<!-- -->23,600 (2024) and $`\sim`$<!-- -->32,200 (2025). The 2022–2023 trough separates the pandemic wave from the later rise, so the 2024–2025 increase is not a continuation of the 2021 peak; it coincides with the blackout, fuel, medicine, and arbovirus crises, though the residual cannot by itself exclude post-acute COVID-19 mortality or coding drift as contributors. Excluding 2021 entirely, the 2022–2025 excess total is $`\sim`$**83,300** (60,700–107,000); including it, 2021–2025 gives $`\sim`$<!-- -->145,700 (117,300–176,200). A 2026 scenario continuation reaches $`\sim`$<!-- -->36,900 (30,600–43,600), but that figure inherits the assumed $`+`$<!-- -->4% death continuation and is not an observation. Inside the simulation, the prior on unregistered deaths is the largest source of width (freezing it narrows the 2025 range by 23%), followed by noise in the 2019 schedule (18%); each other term accounts for 7% or less.

The choice of counterfactual matters as much as anything inside the simulation (Table <a href="#tab:cf" data-reference-type="ref" data-reference="tab:cf">4</a>). Age-adjusted mortality was rising before the crisis in all three fits: by 0.73% a year over 2006–2019 (95% interval 0.40 to 1.06), by 0.42% with a level shift in 2013 ($`-`$<!-- -->0.24 to 1.08), and by 0.95% over 2013–2019 (0.12 to 1.79). The shift term is needed because ONEI’s count of people aged 85+ drops by 9,168 between 2012 and 2013 while both younger elderly groups rise, which is not a demographic path. The rise is therefore likely but its size is uncertain. If it had continued, part of the later increase would have happened without the crisis; if mortality had instead improved at 0.5–1.0% a year, as an external benchmark, the excess would be larger.

| Counterfactual | 2025 | 2022–2025 | 2021–2025 |
|:---|---:|---:|---:|
| Trend 2013–2019 continued ($`+`$<!-- -->0.95%/yr) | 25,700 | 63,700 | 123,900 |
| Trend 2006–2019 continued ($`+`$<!-- -->0.73%/yr) | 27,200 | 68,200 | 128,900 |
| Trend with 2013 shift continued ($`+`$<!-- -->0.42%/yr) | 29,300 | 74,400 | 135,800 |
| Flat 2019 rates | 32,000 | 82,700 | 145,000 |
| Improvement of 0.5%/yr | 35,200 | 92,400 | 155,800 |
| Improvement of 1.0%/yr | 38,400 | 101,900 | 166,400 |
| Flat 2019 rates, simulated | 32,200 | 83,300 | 145,700 |
| Trend continued, simulated | — | 69,400 | 130,300 |
| **Combined estimate** | **30,100** | **76,900** | **138,600** |
| % range | 21,600–37,500 | 48,300–103,600 | 104,000–172,000 |

<a id="tab:cf"></a>Excess deaths under different counterfactuals. Rows above the line are point values at the medians of the inputs. Rows below it are simulation medians, and the last row is the 90% range of the combined estimate. It is not a confidence interval.

The combined estimate is our preferred single statement, because its range includes the choice between a flat and a rising counterfactual: **138,600** excess deaths over 2021–2025 (104,000–172,000), of which 61,700 fall in 2021. Counting registered deaths only, against flat 2019 rates, gives 120,500 for the same years. The choice of reference year matters less: mean 2017–2019 rates are within 1% of 2019 at ages 65–84 and 3% above it at 85+, so 2019 was a comparatively good year and the flat anchor slightly inflates the excess.

<figure id="fig:attrib" data-latex-placement="!htbp">
<img src="../../figures/f14_atribuible.png" />
<figcaption>Why deaths rose while the population fell. Left: change in annual deaths versus 2019 decomposed into population size, ageing, and the change in age-specific rates; the dot is the net observed change including estimated unregistered deaths. Right: excess deaths against the 2019 schedule, median and prior sensitivity range. 2026 is a scenario continuation, not an observation. Bands are prior-predictive under the stated margins and share <span class="math inline"><em>D</em><sub>fac</sub></span> with the central scenario.</figcaption>
</figure>

## Do other official series confirm the deaths?

Of six candidate series, two pass both tests, and both come from the pension system (Table <a href="#tab:proxies" data-reference-type="ref" data-reference="tab:proxies">5</a>, Figure <a href="#fig:proxies" data-reference-type="ref" data-reference="fig:proxies">6</a>).

| Series | Spread | Correlation | 2021 wave | Verdict |
|:---|---:|---:|---:|:---|
| New survivor pensions | 2.1% | 0.86 | 0.64 | usable |
| Pensions that ended | 3.3% | 0.91 | 0.70 | usable |
| Marriages | 6.2% | 0.15 | $`-`$<!-- -->0.50 | no: offices closed, then a rush |
| Residential electricity | 2.6% | 0.90 | $`-`$<!-- -->0.11 | no: follows blackouts |
| Hospital admissions | 5.2% | 0.78 | 1.37 | no: isolation in 2021, then fewer beds |
| Residents of homes for the elderly | 5.3% | 0.81 | $`-`$<!-- -->0.26 | no: follows places available |

<a id="tab:proxies"></a>Six official series tested as a check on registered deaths. *Spread* is the standard deviation of the ratio to registered deaths around its own trend up to 2019 (limit 5%). *Correlation* is with yearly registered deaths over the same years (at least 0.7). *2021 wave* is the rise over 2017–2019 as a share of the rise in registered deaths (0.5 to 2).

**2021–2022: no sign of hidden deaths.** Survivor pensions imply 0.8% more deaths than were registered (90% range $`-`$<!-- -->3.7 to $`+`$<!-- -->5.6), and pensions that ended imply 6.5% fewer ($`-`$<!-- -->10.8 to $`-`$<!-- -->1.9). The highest value compatible with either is about 6%, inside the 0–9% that we allow for unregistered deaths. The first result depends on continuing the slow pre-crisis fall in survivor pensions per death; with a constant ratio, survivor pensions also fall below the register.

**2023–2024: the rise is not confirmed.** Registered deaths were 10% and 19% above the 2017–2019 level in these years. Survivor pensions were 6.4% and 12.5% below theirs, and pensions that ended were about 2% above. This does not show that the registered rise is wrong: a pension that buys little, and relatives who live abroad, both reduce the number of claims. But no independent series that we found supports it, so the excess of 2023–2025 rests on the death register alone. The pension series end in 2024.

**Monthly deaths.** A linear trend with calendar-month effects gives 65,900 excess deaths over 2021–2025 when fitted from 2013, and 72,200 when fitted from 2015 (Figure <a href="#fig:methods" data-reference-type="ref" data-reference="fig:methods">7</a>). This is a lower bound: the method extends the pre-crisis rise in deaths as if nobody had left, so it expects too many deaths.

<figure id="fig:proxies" data-latex-placement="!htbp">
<img src="../../figures/f16_proxies.png" />
<figcaption>Six official series against registered deaths (grey), 2017–2019 average = 100. Blue series pass both tests; orange series fail at least one. Both pension series follow the 2021 wave and then fall away from registered deaths in 2023–2024.</figcaption>
</figure>

<figure id="fig:methods" data-latex-placement="!htbp">
<img src="../../figures/f17_excess_methods.png" style="width:85.0%" />
<figcaption>Excess deaths over 2021–2025 by method, in thousands, with 90% ranges. The combined estimate averages flat 2019 rates and a continued pre-crisis trend.</figcaption>
</figure>

## Projected population

Voter turnout fell sharply between 2018 and 2023; that pattern is compatible with physical absence but also with abstention, logistics, and political factors, and is *not* used as a person count.

<figure id="fig:tri" data-latex-placement="!htbp">
<img src="../../figures/f7_triangulacion.png" style="width:95.0%" />
<figcaption>Triangulation of end-2025 population levels. The central scenario is the study estimand (not a validator); Albizu/housing are soft, assumption-laden anchors, and lie below it.</figcaption>
</figure>

Table <a href="#tab:models" data-reference-type="ref" data-reference="tab:models">6</a> summarizes the three scenarios. The primary uncertainty statement is the across-scenario envelope: against the official end-2021 stock of 10.89 million, the gap by end-2025 spans **1.59–2.25 million**, or **14.6–20.7%**. The central scenario places living population at **8.86 million** (gap **2.02 million**, **18.6%**) against 9.43 million officially, with the floor at 9.30 million and the upper stress case at 8.64 million. Emigration accounts for about **90%** of the central gap, both within the 2022–2025 flow and once the remaining pre-2021 backlog is counted. Measured against the end-2021 stock that ONEI first published (11,113,215), the same population is a gap of 2.25 million (20.2%). The end-2026 continuation places the central scenario near **8.57 million** (envelope 8.33–9.00 million). In simple terms, between roughly one in seven and one in five of the officially counted 2021 population is not there, with the central scenario nearer one in five.

| Scenario | Gap (M) | Gap % | Pop. end-2025 (M) | Pop. end-2026 (M) |
|:---|---:|---:|---:|---:|
| *Null: ONEI at face value* | *1.45* | *13.3* | *9.43* | *9.14* |
| Conservative | 1.59 | 14.6 | 9.30 | 9.00 |
| **Crisis-adjusted central** | **2.02** | **18.6** | **8.86** | **8.57** |
| Upper stress | 2.25 | 20.7 | 8.64 | 8.33 |
| *Envelope (excl. null)* | *1.59–2.25* | *14.6–20.7* | *8.64–9.30* | *8.33–9.00* |

<a id="tab:models"></a>Three scenarios against one base: the official end-2021 stock (10,885,341). Point estimates are closed form; within-scenario 90% bands are prior sensitivity ranges over the stated margins. They are not confidence intervals, carry no coverage property, and no parameter in this paper is informed by a likelihood.

<figure id="fig:headline" data-latex-placement="!htbp">
<figure id="fig:pop">
<img src="../../figures/f1_poblacion.png" />
<figcaption>Official versus scenario living population, 2021–2030 (the central scenario illustrative path in red; post-2026 segment is a non-probabilistic trend scenario).</figcaption>
</figure>
<figure id="fig:cascade">
<img src="../../figures/f3_cascada.png" />
<figcaption>Accounting decomposition under the central scenario medians (2021–2025); illustrative scenario, not identified attribution.</figcaption>
</figure>
<figcaption>Headline population path and accounting decomposition.</figcaption>
</figure>

Regionally, Latin America and the Caribbean still grow ($`\sim`$+$`0.7\%`$ per year; Table <a href="#tab:region" data-reference-type="ref" data-reference="tab:region">8</a>, UN WPP / CEPAL approximations). Cuba shows net population loss of about $`-`$<!-- -->3.2% annually on recent official-path comparisons (9,748,007 to 9,434,593). Among peacetime emigration-driven contractions, Venezuela is the closest regional peer (Table <a href="#tab:hist" data-reference-type="ref" data-reference="tab:hist">7</a>); disaster-driven cases are not treated as peers. By **end-2026**, the central continuation implies about 300,000 further loss: living population near **8.57 million** (across-scenario band 8.33–9.00 M). By end-2026 the upper scenario reaches a gap of 2.55 million (23.4%) and the central scenario 2.32 million (21.3%).

| Case | Cum. loss | Approx. annual | Dominant engine |
|:---|---:|---:|---:|
| Venezuela 2013–24 | $`\sim`$<!-- -->25% | 1–3% | emigration |
| Puerto Rico post-2017 (María era) | large net exit | — | emigration + disaster |
| Cuba 2021–25 (central) | $`\sim`$<!-- -->18.6% (official base) | $`\sim`$<!-- -->3.5–5% | emigration + internal |

<a id="tab:hist"></a>Cuba versus selected peacetime emigration-driven contractions. Cuba row uses the central scenario against the official 2021 base and therefore includes a small remaining register correction ($`U_0`$); it is not like-for-like with the comparators. Comparators are approximate and not window-harmonised. Puerto Rico row confounded by hurricane disaster.

| Country / region | Annual growth |
|:---|---:|
| Guatemala | $`+1.7\%`$ |
| Bolivia | $`+1.4\%`$ |
| Dominican Republic | $`+1.0\%`$ |
| Mexico | $`+0.8\%`$ |
| Colombia | $`+0.7\%`$ |
| *Latin America & Caribbean* | $`+0.7\%`$ |
| Brazil | $`+0.4\%`$ |
| Chile | $`+0.3\%`$ |
| Uruguay | $`+0.1\%`$ |
| Venezuela | $`\approx 0\%`$ (after $`\sim`$<!-- -->25% loss 2013–24) |
| Cuba | $`-3.2\%`$ |

<a id="tab:region"></a>Annual population growth: Cuba versus the region (approximate, rounded). **Row provenance differs and the comparison is not like-for-like:** the peer rows are UN WPP 2024 multi-year averages (United Nations, Department of Economic and Social Affairs, Population Division 2024), whereas Cuba’s is a single-year change on ONEI’s revised official series (9,748,007 to 9,434,593). WPP itself holds Cuba near 10.9 M and would not produce this row. Read the Cuba figure as the official path’s own recent pace, not as a WPP-comparable rate.

# Discussion

## Migration

ONEI’s restated net emigration now exceeds the entries recorded by the United States alone in every year from 2021 to 2024, and the 2025 balance admits 317,320 gross external emigrations (net $`-`$<!-- -->245,264). Only 2024 still falls short of our approximate multi-destination floor. This paper therefore treats the official headcount as a ceiling and contrasts it with exit-correcting sources (Figure <a href="#fig:tri" data-reference-type="ref" data-reference="fig:tri">8</a>).

## Excess mortality against the 2019 schedule

The one documented instance of the death register being revised downward is instructive. We use the published figure, but the pre-revision total would raise 2022 excess mortality from $`\sim`$<!-- -->14,800 to $`\sim`$<!-- -->23,800 and the 2022–2025 post-pandemic total from $`\sim`$<!-- -->83,300 to $`\sim`$<!-- -->92,200. This is the empirical anchor for how much slack the register demonstrably has: a first total 7.5% above the final one in a single year, just below the 9% cap on $`D_{\mathrm{fac}}`$, which is why that cap is retained rather than raised. The inference is weaker than it looks: a *downward* revision shows the register can shed deaths after publication, which bounds its revision volatility, not the number of deaths it is missing. Using that magnitude to cap an *under*-count multiplier is a heuristic, not an observation of under-count. It cuts both ways—a register that can shed 8,951 deaths without explanation is not fully trustworthy, but one that published a 54% single-year surge in 2021 (109,080 to 167,645) is also not one that hides at scale. The pension series agree with that reading for 2021–2022, where they leave room for at most about 6% of deaths to be missing. The pre-revision figure is a press report (Barrenechea 2023), not a figure we hold in an ONEI table, and is statused accordingly.

The two engines meet in the mortality decomposition. Emigration removes working-age adults, which raises the elderly share, which raises deaths even with an unchanged health system: that is the $`\sim`$<!-- -->17,600 additional deaths a year the ageing term measures. How much of that ageing is migration-induced is *not* identified here—the term is computed from the observed ONEI age structure, and Cuba’s fertility transition was already generating ageing decades before the crisis—so it should be read as ageing from all causes combined, of which selective exit is one. On top of it sits a rise in age-specific rates worth $`\sim`$<!-- -->32,200 deaths a year that ageing does not explain, or $`\sim`$<!-- -->30,100 on the combined estimate. It is concentrated in 2024–2025 and still rising in the 2026 scenario. The policy-relevant asymmetry is that emigration can reverse, whereas neither those deaths nor the births that did not occur can. Two properties make the excess estimate more robust than the population scenarios it sits beside. It is less exposed to the migration dispute than a crude rate: $`E_t`$ moves only 2,600 deaths between the official and central-scenario stocks, which is 8% of the 2025 excess. And it uses observed ages for every year to 2025. It is *not* insensitive to the counterfactual trend, which is why we prefer the combined estimate. It remains conditional on registered deaths being close to complete—an assumption the infant-mortality sentinel makes plausible for institutional deaths but does not establish, which the pension series support for 2021–2022 and leave open for 2023–2025, and which the $`D_{\mathrm{fac}}`$ prior is meant to absorb rather than resolve. Its principal weakness is the opposite of the population models’: the mechanism is unidentified. Blackouts, fuel-driven ambulance and dialysis failures, drug shortages, delayed oncology, and the 2025–2026 arbovirus waves are all plausible pathways, and none is separately estimated here; the estimate is an association with the crisis period, not a cause-of-death attribution. WFP food-insecurity and anaemia indicators, and the fall in agricultural GDP, are discussed only as *contextual* amplifying pathways (World Food Programme 2024); they do not enter $`D_{\mathrm{fac}}`$ or the decomposition (Karlinsky and Kobak 2021; Msemburi et al. 2023).

## Projected population

The central scenario is retained because the IMR consistency check shrinks the need for large hidden-death multipliers and focuses residual uncertainty on migration (García et al. 2019; Pérez-Riverol 2026b). It is not an identified point estimate: absolute loss remains $`\sim`$<!-- -->90% migratory under the central scenario’s priors, and $`U_0`$ with $`M>1`$ can describe the same outdated-register defect. The electoral roll and school enrolment suggest that its extra emigration may be too high. The envelope leads, but not because it is wider: the central scenario’s 90% band (8.48–9.23 M, 0.75 M wide) is in fact *wider* than the across-scenario envelope (0.66 M) and clears its lower end, though its upper end sits inside the envelope. The two measure different things—the band is a prior-predictive spread conditional on one assumption set, the envelope is the span across assumption sets—and the envelope leads because disagreement about assumptions, not sampling within them, is what actually drives the answer. The scientific lead is the 0.57 million by which the central scenario falls below ONEI’s own end-2025 figure. The 2.02 million (18.6%) gap against the official 2021 base is the sum of that correction and the 1.45 million ONEI has itself already published; the two must not be quoted interchangeably. Exit is age- and sex-selective; it ages the island and structurally depresses fertility (Coleman 2006; Díaz-Briquets 2014; Lee and Mason 2014). The natural balance, positive in 2019, fell to $`-`$<!-- -->68,150 in 2025.

A 2026 census conducted under standard practice would be informative; the working end-2026 scenario band is 8.33–9.00 million rather than the 10.9 million World Population Prospects path under still-low net-emigration assumptions (United Nations, Department of Economic and Social Affairs, Population Division 2024).

# Disclaimers

**Limitations.** There has been no census since 2012; ONEI’s $`\sim`$<!-- -->24-month emigration rule lags recent exits; destination microdata are incomplete; U.S. “settled” administrative totals are not ACS stock; housing-occupancy assumptions are fragile; ageing sketches are not cohort-component projections; life expectancy re-expresses mortality; 2026–2030 paths are scenarios. $`U_0`$ and $`M`$ can describe the same register lag; destination encounter ceilings can inflate unique persons; within-scenario intervals are conditional on one assumption set and should not be read as bounding the structural uncertainty, which the envelope carries instead. The mortality decomposition uses six age groups. Its population by age is observed to 2025, but it is ONEI’s own table and depends on the restated register; only 2026 is projected. The excess against the 2019 schedule assumes that Cuban mortality would neither have improved nor worsened after 2019. The combined estimate relaxes that, with weights that are our judgement. Both share $`D_{\mathrm{fac}}`$ with the central scenario, so they are not independent of the headcount scenario. Excess deaths against the 2019 schedule are an association with the crisis period, not a cause-of-death attribution. The rise in deaths of 2023–2025 rests on the death register alone: the two pension series that track deaths do not show it for 2023–2024 and are not yet published for 2025. All the series used as checks are official, so they test whether state sources agree with each other, not whether they are right. Food-insecurity indicators are contextual only.

The size of the pre-crisis mortality trend is uncertain. It rests on 14 yearly values, and it is not statistically distinguishable from zero once a level shift in 2013 is allowed for. The choice of counterfactual is as important as any uncertainty inside the simulation, and the combined estimate is the only range here that includes it.

**Status.** This is a preprint and has not been peer reviewed. The three scenarios are prior narratives, not identified estimators of a unique living population, and reported bands are prior-predictive spreads rather than sampling error from data.

**Data and code availability.** ONEI tables and a machine-readable claim sheet are in the public repository <https://github.com/ypriverol/cubascience> under `demographics/`. Interactive companion: <https://ypriverol.github.io/cubascience/demographics/>. Monte Carlo scripts (`scripts/model_*.py`) and the mortality decomposition (`scripts/attributable_mortality.py`) write summaries to `artifacts/`. Supplementary PDF: `manuscript/en/cuba-depopulation-2021-2026-supplement.pdf` (Pérez-Riverol 2026c). Third-party literature is cited, not redistributed.

**Competing interests.** None declared.

<div id="refs" class="references csl-bib-body hanging-indent">

<div id="ref-aburto2022" class="csl-entry">

Aburto, José Manuel, Jonas Schöley, Ilya Kashnitsky, et al. 2022. “Quantifying Impacts of the COVID-19 Pandemic Through Life-Expectancy Losses: A Population-Level Study of 29 Countries.” *International Journal of Epidemiology* 51 (1): 63–74. <https://doi.org/10.1093/ije/dyab207>.

</div>

<div id="ref-albizu2023le" class="csl-entry">

Albizu-Campos Espiñeira, Juan Carlos. 2023. *La Caída de La Esperanza de Vida Al Nacer En Cuba. De La Crisis Sanitaria a La Humanitaria*. Horizonte Cubano. Cuba Capacity Building Project, Columbia Law School. <https://horizontecubano.law.columbia.edu/news/la-caida-de-la-esperanza-de-vida-al-nacer-en-cuba-de-la-crisis-sanitaria-la-humanitaria>.

</div>

<div id="ref-albizu2024" class="csl-entry">

Albizu-Campos Espiñeira, Juan Carlos. 2024. *Cuba. Una rápida Mirada a La Emigración y La Población*. Horizonte Cubano. Cuba Capacity Building Project, Columbia Law School. <https://horizontecubano.law.columbia.edu/news/cuba-una-rapida-mirada-la-emigracion-y-la-poblacion>.

</div>

<div id="ref-albizu2025" class="csl-entry">

Albizu-Campos Espiñeira, Juan Carlos. 2025. *Cuba: Demographic or Systemic Crisis?* Horizonte Cubano. Cuba Capacity Building Project, Columbia Law School. <https://horizontecubano.law.columbia.edu/news/cuba-demographic-or-systemic-crisis>.

</div>

<div id="ref-press_register_2022" class="csl-entry">

Barrenechea, José Gabriel. 2023. *El Extraño Caso de Los 9 Mil Muertos Desaparecidos En Cuba*. Latinoamérica 21, published in El Universal. <https://www.eluniversal.com.mx/opinion/latinoamerica21/el-extrano-caso-de-los-9-mil-muertos-desaparecidos-en-cuba/>.

</div>

<div id="ref-berdine2018" class="csl-entry">

Berdine, Gilbert, Vincent Geloso, and Benjamin Powell. 2018. “Cuban Infant Mortality and Longevity: Health Care or Repression?” *Health Policy and Planning* 33 (6): 755–57. <https://doi.org/10.1093/heapol/czy033>.

</div>

<div id="ref-bongaarts2009" class="csl-entry">

Bongaarts, John, and Tomáš Sobotka. 2012. “A Demographic Explanation for the Recent Rise in European Fertility.” *Population and Development Review* 38 (1): 83–120. <https://doi.org/10.1111/j.1728-4457.2012.00473.x>.

</div>

<div id="ref-bronnum2023" class="csl-entry">

Brønnum-Hansen, Henrik, Juan Carlos Albizu-Campos Espiñeira, Camila Perera, and Ingelise Andersen. 2023. “Trends in Mortality Patterns in Two Countries with Different Welfare Models: Comparisons Between Cuba and Denmark 1955–2020.” *Journal of Population Research* 40 (2). <https://doi.org/10.1007/s12546-023-09296-w>.

</div>

<div id="ref-coleman2006" class="csl-entry">

Coleman, David. 2006. “Immigration and Ethnic Change in Low-Fertility Countries: A Third Demographic Transition.” *Population and Development Review* 32 (3): 401–46. <https://doi.org/10.1111/j.1728-4457.2006.00131.x>.

</div>

<div id="ref-diazbriquets2014" class="csl-entry">

Díaz-Briquets, Sergio. 2014. “Accounting for Recent Fertility Swings in Cuba.” *Population and Development Review* 40 (4): 677–93. <https://doi.org/10.1111/j.1728-4457.2014.00006.x>.

</div>

<div id="ref-diazbriquets1982" class="csl-entry">

Díaz-Briquets, Sergio, and Lisandro Pérez. 1982. “Fertility Decline in Cuba: A Socioeconomic Interpretation.” *Population and Development Review* 8 (3): 513–38. <https://doi.org/10.2307/1972378>.

</div>

<div id="ref-eclac2022" class="csl-entry">

Economic Commission for Latin America and the Caribbean (ECLAC). 2023. *Latin America and the Caribbean Demographic Observatory 2022*. United Nations ECLAC. <https://doi.org/10.18356/9789210055840>.

</div>

<div id="ref-pagegarcia2020" class="csl-entry">

García, Jenny, Gerardo Correa, and Brenda Rousset. 2019. “Trends in Infant Mortality in Venezuela Between 1985 and 2016: A Systematic Analysis of Demographic Data.” *The Lancet Global Health* 7 (3): e331–36. <https://doi.org/10.1016/S2214-109X(18)30479-0>.

</div>

<div id="ref-hollerbach1984" class="csl-entry">

Hollerbach, Paula E., Sergio Díaz-Briquets, and Kenneth Hill. 1984. “Fertility Determinants in Cuba.” *International Family Planning Perspectives* 10 (1): 12–20. <https://doi.org/10.2307/2948029>.

</div>

<div id="ref-karlinsky2021" class="csl-entry">

Karlinsky, Ariel, and Dmitry Kobak. 2021. “Tracking Excess Mortality Across Countries During the COVID-19 Pandemic with the World Mortality Dataset.” *eLife* 10: e69336. <https://doi.org/10.7554/eLife.69336>.

</div>

<div id="ref-kitagawa1955" class="csl-entry">

Kitagawa, Evelyn M. 1955. “Components of a Difference Between Two Rates.” *Journal of the American Statistical Association* 50 (272): 1168–94. <https://doi.org/10.1080/01621459.1955.10501299>.

</div>

<div id="ref-lee2014" class="csl-entry">

Lee, Ronald, and Andrew Mason. 2014. “Is Low Fertility Really a Problem? Population Aging, Dependency, and Consumption.” *Science* 346 (6206): 229–34. <https://doi.org/10.1126/science.1250542>.

</div>

<div id="ref-lesthaeghe2010" class="csl-entry">

Lesthaeghe, Ron. 2010. “The Unfolding Story of the Second Demographic Transition.” *Population and Development Review* 36 (2): 211–51. <https://doi.org/10.1111/j.1728-4457.2010.00328.x>.

</div>

<div id="ref-minsap_aes" class="csl-entry">

Ministerio de Salud Pública. 2026. *Anuario Estadístico de Salud 2025*. Dirección de Registros Médicos y Estadísticas de Salud.

</div>

<div id="ref-msemburi2023" class="csl-entry">

Msemburi, William, Ariel Karlinsky, Victoria Knutson, Serge Aleshin-Guendel, Somnath Chatterji, and Jon Wakefield. 2023. “The WHO Estimates of Excess Mortality Associated with the COVID-19 Pandemic.” *Nature* 613: 130–37. <https://doi.org/10.1038/s41586-022-05522-2>.

</div>

<div id="ref-onei_census" class="csl-entry">

ONEI. 2022. *Census Postponement and Demographic Programme Notes*.

</div>

<div id="ref-onei_revision" class="csl-entry">

ONEI. 2024. *Effective Population Revision Reported to the National Assembly*.

</div>

<div id="ref-onei_ad" class="csl-entry">

ONEI. 2025a. *Anuario Demográfico de Cuba 2024*. Oficina Nacional de Estadística e Información.

</div>

<div id="ref-onei_2025" class="csl-entry">

ONEI. 2025b. *Indicadores Demográficos 2025 and Anuario Demográfico Tables*. <a href="https://www.onei.gob.cu/poblacion-0" class="uri">Https://www.onei.gob.cu/poblacion-0</a>.

</div>

<div id="ref-onei_aec" class="csl-entry">

ONEI. 2026. *Anuario Estadístico de Cuba 2025*. Oficina Nacional de Estadística e Información.

</div>

<div id="ref-repo" class="csl-entry">

Pérez-Riverol, Yasset. 2026a. *CubaScience Demographics Companion Repository*. <a href="https://github.com/ypriverol/cubascience" class="uri">Https://github.com/ypriverol/cubascience</a>.

</div>

<div id="ref-modeld" class="csl-entry">

Pérez-Riverol, Yasset. 2026b. *Model d Sentinel-Anchored Monte Carlo Implementation*. File `demographics/scripts/model_from_2021.py` in.

</div>

<div id="ref-modele_supp" class="csl-entry">

Pérez-Riverol, Yasset. 2026c. *Model e Vital Reconstruction (HSDS) — Supplementary Materials*. File `demographics/manuscript/en/cuba-depopulation-2021-2026-supplement.pdf` in.

</div>

<div id="ref-destinations" class="csl-entry">

Pérez-Riverol, Yasset. 2026d. *Settled Destinations Ledger (Aggregated Public Statistics)*. File `demographics/data/destinations_settled.csv` in.

</div>

<div id="ref-pew_cuban" class="csl-entry">

Pew Research Center. 2023. *Facts on Hispanics of Cuban Origin in the United States, 2021*. Pew Research Center, Race and Ethnicity fact sheet. <https://www.pewresearch.org/race-and-ethnicity/fact-sheet/u-s-hispanics-facts-on-cuban-origin-latinos/>.

</div>

<div id="ref-preston2001" class="csl-entry">

Preston, Samuel H., Patrick Heuveline, and Michel Guillot. 2001. *Demography: Measuring and Modeling Population Processes*. Blackwell.

</div>

<div id="ref-un_wpp" class="csl-entry">

United Nations, Department of Economic and Social Affairs, Population Division. 2024. *World Population Prospects 2024*. <a href="https://population.un.org/wpp/" class="uri">Https://population.un.org/wpp/</a>.

</div>

<div id="ref-cbp_encounters" class="csl-entry">

U.S. Customs and Border Protection. 2024. *Nationwide Encounters*. CBP Enforcement Statistics; Cuba obtained as a citizenship filter. <https://www.cbp.gov/newsroom/stats/nationwide-encounters>.

</div>

<div id="ref-wfp_cuba" class="csl-entry">

World Food Programme. 2024. *Cuba Country Brief / Food-Security Assessments*.

</div>

<div id="ref-who_mortality_db" class="csl-entry">

World Health Organization. 2026. *WHO Mortality Database: Cuba, ICD-10 Detailed Tabulation*. WHO Department of Data and Analytics. <https://platform.who.int/mortality>.

</div>

</div>
