# DS-A6 | Analysis plan

Written 2026-12-23 12:02 (Asia/Shanghai), before the contrasts marked **new** below were calculated.

## What was already known

This is **not** a pre-registration. The oolite minus pellet difference in the 13 matched rocks (+179 ppm, 12 of 13 positive) had already been calculated in the earlier REY project and in DS-A2, so the primary estimate could not surprise anyone. What the plan fixes is everything around it: the negative controls, the pass and fail rules, the sensitivity checks and the decision rule.

## Question and estimand

- **Decision:** a plant can feed oolite-rich or pellet-rich phosphate grains taken from the same rock.
- **Policy estimand (primary):** the average over rocks that contain both grain types of (mean in-situ sum-REY of oolites minus mean in-situ sum-REY of pellets), each rock weighted equally, in ppm.
- **Mechanistic claim (secondary, expected to fail):** "being an oolite causes a grain to hold more REY". The DAG has unobserved common causes, so this will be reported as association whatever the numbers say.

## Primary analysis

Mean of the within-rock differences, 95% t interval with (number of rocks - 1) degrees of freedom. Rock bootstrap (10,000 resamples, seed 42) and an exact sign-flip test as companions.

## Alternative estimators (all reported)

Pooled spots; layer-adjusted; rock fixed effects with and without core/rim position; same-position pairs only; log ratio; sum-REY divided by P2O5.

## Negative controls (new)

- **Primary negative-control outcome: CaO (EPMA).** Both grain types are apatite, so CaO should not depend on grain type. A clear difference would mean the spots are not comparable (mixing, alteration, spot quality).
- **Secondary: EPMA analytical total**, a measurement-quality variable.
- **Rule**, using the same within-rock contrast divided by the spot SD: **fail** if the 95% interval excludes 0; **weak pass** if it includes 0 but also includes an effect as large as the one for sum-REY; **pass** if it includes 0 and excludes that size.
- **Position check:** rim minus core within the same rock and grain type. If its absolute mean exceeds half the primary estimate, position is a serious rival explanation.
- **Placebo labels:** grain-type labels shuffled within rocks, 5,000 times.

## Sensitivity (new)

Leave one rock out; leave one layer out; omitted-variable robustness value (Cinelli and Hazlett 2020) benchmarked against core/rim position; Rosenbaum-type gamma for the signed-rank test; worst-case bounds for the 13 rocks where only one grain type was measured.

## Trade-offs (new)

The same contrast for U, Cd, As, Pb and Th, with Holm correction over the five.

## Decision rule

This dataset can never justify installing a sorting step, because spot analyses of apatite are not plant feed. The most it can support is a small pilot. **Pilot** only if (a) the primary interval excludes 0, (b) the sign survives every leave-one-out run and every alternative estimator, and (c) the primary negative control does not fail. Otherwise **no pilot; collect better data first**. Any contaminant that is higher in oolites after Holm correction becomes a mandatory pilot measurement.

## Exploratory (not covered by the rules)

Layer differences, comparison of in-situ with bulk sum-REY, pilot sample size, break-even cost.
