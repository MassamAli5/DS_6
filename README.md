# DS-A6 | Causal Claim and Sensitivity Analysis

If a plant fed oolite-rich instead of pellet-rich phosphate grains from the same rock, how much would total rare earth element and yttrium content (∑REY) change, and how far can that claim be trusted?

**Course:** Data Science, DS-A6. **Author:** Massam Ali.

## Result in brief

| Item | Result |
|---|---|
| Estimand | Average within-rock difference, oolites minus pellets, 13 rocks with both types |
| Estimate | 179 ppm (95% interval 91 to 268); 12 of 13 rocks positive |
| Seven estimators | 166 to 197 ppm |
| Mechanism ("oolite formation causes REY enrichment") | Not identified, reported as association |
| Negative control (CaO) | Passes the rule written beforehand, wide interval |
| Hidden bias | Significance lost above gamma = 1.4, a modest amount |
| Trade-off | Uranium about 22% higher in oolites |
| Decision | Small pilot at most; no sorting step |

## Data

Tables S1 (bulk rock, 29 samples) and S2 (103 in-situ spots) of the supplementary workbook of Ali et al. (2026), *Journal of Asian Earth Sciences* 298, 106927, doi:10.1016/j.jseaes.2025.106927.

The workbook is **not included** because redistribution permission is pending. Save it as `data/raw/Supplementray_Files.xlsx`. The notebook checks its SHA-256: `17343594cd7317c950a5ab7fd713c0928859a0a333ac20798d9da6ce645dd18b`. Some result files contain rock-level values derived from the published tables. No data were generated or altered.

## Files

| Path | Content |
|---|---|
| `notebooks/DS-A6_causal_sensitivity.ipynb` | Full analysis, runs top to bottom |
| `docs/analysis_plan.md` | Question, negative controls and decision rules, written before the new checks |
| `docs/assumptions_table.md` | DAG nodes and assumptions |
| `docs/AI_use_log.md` | AI tasks, accepted and rejected advice, verification |
| `docs/platform_summary.md` | Summary for the course platform |
| `reports/DS-A6_report.md`, `.pdf` | Report |
| `reports/DS-A6_decision_memo.md`, `.pdf` | Responsible-decision memo |
| `figures/` | Seven figures written by the notebook |
| `results/` | Raw results written by the notebook; `evidence_log.csv` lists supporting and challenging evidence |
| `src/build_pdf.py` | Builds the two PDFs from the Markdown files |

## Reproduce

Windows PowerShell, from the project folder:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
```

1. Put the workbook in `data/raw/`.
2. Open `notebooks/DS-A6_causal_sensitivity.ipynb` in VS Code, select the `.venv` kernel, restart it and run all cells.
3. Check `results/headline.json`: `estimate_ppm` 179.3733, `ci_low` 90.5493, `ci_high` 268.1972, `gamma_max` 1.4.
4. Optional: `.\.venv\Scripts\python.exe src\build_pdf.py` rebuilds the PDFs after editing the Markdown files.

All random steps use seed 42. `results/run_info.json` records the environment of the last run.

## Claim boundary

**Supported:** in 13 rocks of this section, oolite grains hold more ∑REY than pellet grains. If the analysed spots represent the grains, choosing oolites would raise the ∑REY of the grains chosen.

**Not supported:** that grain type causes the enrichment; that sorting would raise the grade of plant feed; an average effect for the deposit or for other deposits; that sorting is worth its cost.

## Evidence kept against the claim

- Rock LPL_KG5 reverses (-237 ppm).
- The signed-rank bound breaks at a modest hidden bias (gamma = 1.4).
- Pellets have slightly more Al₂O₃ and less P₂O₅, found in an unplanned check.
- Grain ∑REY and bulk-rock ∑REY are unrelated (Spearman rho = -0.05).
- With wide extreme-fill bounds the sign is unknown for all 26 rocks (-45 to 305 ppm).

## Disclosures

- The main difference was already known from earlier coursework (DS-A2 and the REY project). Only the new checks were planned in advance.
- Rock labels are inferred from spot numbers. They match Table S1 but still need confirmation from the sample records.
- Claude (Anthropic) drafted the plan, code and text. See `docs/AI_use_log.md`.
