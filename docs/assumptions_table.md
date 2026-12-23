# DS-A6 | DAG nodes and assumptions

## Nodes

| Node | Role | Measured? | How it is handled |
|---|---|---|---|
| Grain type | Action (oolite or pellet) | Yes | Compared within rock |
| ∑REY | Outcome | Yes, LA-ICP-MS spots | Rock-level means |
| Rock setting (layer, lithology, seawater) | Confounder | Through the rock label | Blocked by comparing within rock |
| Core/rim position | Confounder created by the spot plan | Yes | Same-position estimate and rim-core check |
| Formation environment (energy, reworking, burial time) | Confounder | **No** | Cannot be adjusted; sensitivity analysis only |
| Pore-water uptake | Mediator | **No** | Must not be adjusted for |
| Apatite Sr, U | Products of the mediator | Yes | Left out of the model; shown as a bad control |
| Spot analysed | Collider | All data are conditional on it | Cannot be undone; stated as a limit |
| Late alteration | Cause of selection and of ∑REY | **No** | Partly probed by CaO |
| Spot plan | Cause of grain type and position in the sample | **No** | Position check |
| CaO | Negative-control outcome | Yes, EPMA | Should not depend on grain type |

## Assumptions

| # | Assumption | Needed for | Evidence | If it is wrong |
|---|---|---|---|---|
| 1 | The number before the dash identifies the rock | Both claims | All 26 labels match number and layer in Table S1 | Pairs would mix rocks; the layer-adjusted estimate (190 ppm) becomes the fallback |
| 2 | Analysed spots represent the grains of that rock | Both claims | None; 1 to 6 spots per type and rock | The estimate describes spots, not material a plant could take |
| 3 | Core/rim position does not create the difference | Both claims | Same-position estimate 166 ppm; rim minus core 19 ppm (-83 to 120) | Part of the difference is a sampling artefact |
| 4 | Both types were measured equally well | Both claims | CaO and EPMA total pass, with wide intervals | The difference could be analytical |
| 5 | Taking grains does not change their chemistry | Policy claim | None | Processing changes the gain |
| 6 | One rock's choice does not affect another | Policy claim | None | Blending would change the average |
| 7 | No unobserved common cause of grain type and ∑REY | Mechanistic claim | None, and geologically not credible | Reason for the downgrade to association |
| 8 | Matched rocks resemble the rest of the deposit | ATE | None | Extreme-fill bounds: 14 to 269 ppm, or -45 to 305 ppm with a wider range |
