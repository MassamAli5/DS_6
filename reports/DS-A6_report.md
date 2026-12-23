# DS-A6 | Causal Claim and Sensitivity Analysis

Massam Ali. Data: Ali et al. (2026), Tables S1 and S2. Code: `notebooks/DS-A6_causal_sensitivity.ipynb`.

## 1. Result in brief

- **Question.** If a plant fed oolite-rich instead of pellet-rich phosphate grains from the same rock, how much would the ∑REY of those grains change?
- **Estimate.** Oolites hold 179 ppm more ∑REY than pellets from the same rock (95% interval 91 to 268; 13 rocks, 12 of them positive).
- **What this supports.** A statement about *choosing* grains in these 13 rocks, if the analysed spots represent the grains. It does not show that being an oolite *causes* higher REY. That claim is not identified and is downgraded to association.
- **Weak points.** A modest hidden bias would remove the statistical significance, one rock reverses, and ∑REY in grains is unrelated to ∑REY in the whole rock.
- **Decision.** A small pilot at most. Uranium is also higher in oolites and must be measured.

## 2. Three claims kept apart

| Claim | Evidence | Status |
|---|---|---|
| Association: oolite spots have higher ∑REY | Pooled difference 197 ppm over 103 spots | Supported |
| Prediction: grain type helps to guess ∑REY in an unseen rock | Error falls from 121 to 94 ppm when a whole rock is held out | Supported here, untested elsewhere |
| Intervention: choosing oolites changes the ∑REY of the material | Within-rock difference 179 ppm | Supported only under assumptions 1 to 6 |
| Mechanism: oolite formation causes REY enrichment | Unobserved common causes | **Not identified** |

## 3. Estimand

Units are rocks that contain both grain types (13 of 26). The action is to take the oolites or the pellets from a rock. The outcome is the mean in-situ ∑REY of the grains taken, in ppm.

**Policy estimand:** the average over the matched rocks of *Y(take oolites)* minus *Y(take pellets)*, with each rock counted equally.

It is not the ATE for the deposit, because the other 13 rocks have only one grain type measured.

## 4. DAG and assumptions

![DAG for grain type and ∑REY](../figures/fig1_dag.png)

*Figure 1. Dashed boxes were not measured. One arrow (rock setting to CaO) is in the code but not drawn.*

The arrows are geological judgement. Two of them have support in the literature: sedimentary apatite takes up REY from pore water during early diagenesis, and pelletal and concretionary grains, and grain centres and rims, can differ in their REY (Lumiste et al. 2019).

A d-separation check in the notebook shows that adjusting for rock and core/rim position leaves a non-causal path open through the formation environment. Even if that were measured, using analysed spots only opens another path through late alteration.

| # | Assumption | Needed for | Testable here? | Judgement |
|---|---|---|---|---|
| 1 | The number before the dash identifies the rock | Both | Partly: 26 of 26 labels match Table S1 | Plausible, confirm from records |
| 2 | Analysed spots represent the grains of that rock | Both | No, 1 to 6 spots per type and rock | **Weak**, main risk |
| 3 | Core/rim position does not create the difference | Both | Yes | Checked |
| 4 | Both types were measured equally well | Both | Partly | Checked, low power |
| 5 | Taking grains does not change their chemistry | Policy | No | Plausible for physical sorting |
| 6 | One rock's choice does not affect another | Policy | No | Plausible |
| 7 | No unobserved common cause of grain type and ∑REY | Mechanism | No | **Not credible** |
| 8 | Matched rocks resemble the rest of the deposit | ATE | No | Not assumed |

## 5. Estimate

![Within-rock pairs](../figures/fig2_within_rock_pairs.png)

*Figure 2. Mean ∑REY of oolites and pellets in each matched rock.*

The mean difference is 179 ppm (t interval 91 to 268; rock bootstrap 94 to 248; median 194; exact sign-flip p = 0.003). In relative terms oolites hold 1.43 times as much ∑REY as pellets (1.20 to 1.70).

![Alternative estimators](../figures/fig3_estimators.png)

*Figure 3. Seven estimators, 166 to 197 ppm.*

Adjusting for layer or rock hardly changes the answer, and neither does comparing cores only with cores and rims only with rims. The agreement is weaker evidence than it looks, because all seven use the same spots and share assumption 2.

## 6. Sensitivity

| Check | Result | Reading |
|---|---|---|
| Leave one rock out | 159 to 214 ppm | No single rock carries the average |
| Leave one layer out | 165 to 198 ppm | Sign holds |
| Robustness value | 0.52 (0.40 for significance) | Looks strong, but treats spots as independent |
| Signed-rank bound | Significance lost above gamma = 1.4 | **A modest hidden bias is enough** |
| The same without LPL_KG5 | gamma = 2.7 | The reversed rock makes the test fragile |
| All 26 rocks, extreme fill | 14 to 269 ppm, or -45 to 305 ppm with a wider range | Sign not established for the deposit |

![Hidden confounder plot](../figures/fig4_hidden_confounder.png)

*Figure 4. Estimate left after a hidden confounder. Blue points show how weak the measured variables are.*

The measures disagree. The signed-rank bound is the more relevant one because it uses rocks, not spots. The measured variables near the origin of Figure 4 are poor yardsticks: the real rival, formation environment, was never measured.

## 7. Negative controls and refutation

![Negative controls and shuffled labels](../figures/fig5_refutation.png)

*Figure 5. Negative controls (left) and shuffled labels (right).*

- **CaO (primary negative control): pass**, by the rule written beforehand. The difference is 0.32 SD (-0.31 to 0.95), against 1.18 SD for ∑REY.
- **EPMA total (secondary): pass**, 0.35 SD (-0.15 to 0.84).
- These passes are not strong evidence. The intervals still allow differences of almost one SD.
- **Rim minus core:** 19 ppm (-83 to 120) in 8 rocks. Position is not a serious rival on average.
- **Shuffled labels:** 5,000 shuffles average about zero, and none is as large as the real estimate (p = 0.0002).
- **Evidence against a clean comparison.** An unplanned check found slightly more Al₂O₃ and slightly less P₂O₅ in pellets. Pellet spots may include a little clay. This cannot explain the gap by dilution (176 ppm after scaling by P₂O₅), but the grain types differ in more than shape.
- **A bad control.** Adding U to the model lowers the estimate from 186 to 134 ppm. U is probably a product of the same pore-water uptake, so it is not a valid adjustment.

## 8. Heterogeneity

![Differences by host rock](../figures/fig6_heterogeneity.png)

*Figure 6. All nine phosphorite-hosted rocks agree. The two extreme rocks are in other hosts.*

The mean difference is 116 ppm in LPL (3 rocks), 202 ppm in MPL (5) and 195 ppm in UPL (5). The host-rock pattern was noticed after seeing the data, so it is a hypothesis. For one new rock the 95% prediction interval is -153 to 512 ppm: a single rock could easily show no gain.

## 9. Trade-offs and distance from a plant

Uranium is higher in oolites by 6.2 ppm (2.0 to 10.3; Holm p = 0.03), about 22% above pellets. As, Pb and Th show no clear difference. Cd reads zero in 47 of 103 spots, so its contrast means little.

![In-situ against bulk](../figures/fig7_insitu_vs_bulk.png)

*Figure 7. Grain ∑REY against whole-rock ∑REY for 26 rocks.*

Across rocks, in-situ and bulk ∑REY are unrelated (Spearman rho = -0.05). The amount of apatite in the rock probably dominates the grade. A gain measured on grains must be measured again on real plant feed.

## 10. Limits

- One section, 13 matched rocks, 1 to 6 spots per grain type and rock.
- Neighbouring rocks in a section may resemble each other, so 13 rocks may carry less information than 13 independent ones.
- The main difference was known before the plan was written. Only the new checks were fixed in advance.
- No data on cost, price, recovery or sorting purity.

## References

- Ali, M., et al. (2026). Phosphogenesis of Kakul Garlaniyan phosphorites during the early Cambrian in northeastern Pakistan. *Journal of Asian Earth Sciences*, 298, 106927. doi:10.1016/j.jseaes.2025.106927
- Cinelli, C., Hazlett, C. (2020). Making sense of sensitivity: extending omitted variable bias. *Journal of the Royal Statistical Society Series B*, 82(1), 39-67. doi:10.1111/rssb.12348
- Lipsitch, M., Tchetgen Tchetgen, E., Cohen, T. (2010). Negative controls: a tool for detecting confounding and bias in observational studies. *Epidemiology*, 21(3), 383-388. doi:10.1097/EDE.0b013e3181d61eeb
- Lumiste, K., et al. (2019). REE+Y uptake and diagenesis in Recent sedimentary apatites. *Chemical Geology*, 525, 268-281. doi:10.1016/j.chemgeo.2019.07.034
- Rosenbaum, P. R. (2002). *Observational Studies*, 2nd ed. Springer.
