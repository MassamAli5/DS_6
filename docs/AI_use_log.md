# DS-A6 | AI-use log

## Tool and tasks

I used Claude (Anthropic). For this assignment its role was larger than code help, so I list it in full. Claude:

- read my public repositories to learn how my earlier assignments are organised;
- proposed the causal question, the estimand and the DAG;
- wrote the analysis plan, the notebook code, the figures, the report, the memo, the README and the first draft of this log;
- ran the notebook in its own environment and checked the outputs.

I chose the dataset (my published phosphorite data), approved the question, and am responsible for the final work.

## Advice accepted

- Compare oolites and pellets within the same rock.
- Report the mechanism as association because formation environment is unobserved.
- Fix negative controls and pass/fail rules before calculating them.
- Group by rock, not by spot.

## Advice not followed

- Claude first suggested the public LaLonde job-training dataset as the safer choice. I used my own phosphorite data.

## Errors found in Claude's drafts and corrected

- A draft text said the worst-case bounds for all 26 rocks include zero. The first calculation gave 14 to 269 ppm, which does not. The text was corrected and a wider version (-45 to 305 ppm) was added; both are reported.
- A draft text said hidden confounding "would have to be strong". The signed-rank bound (gamma = 1.4) shows that a modest bias is enough. The text was rewritten.
- The first DAG figure had arrows hidden behind boxes and was redrawn.

## My independent verification (to be completed by me)

Tick a box only after doing it. Delete any line that was not done.

- [ ] Ran the notebook from a restarted kernel on my computer without errors. Date: ______
- [ ] Compared my `results/headline.json` with the values in the README.
- [ ] Recalculated one rock by hand in Excel (for example UPL KG-25: oolite mean minus pellet mean = 215.25 ppm).
- [ ] Checked from the original sample records that the number before the dash is the KG sample number.
- [ ] Reviewed every arrow of the DAG as a geologist. Changes made: ______
- [ ] Read the report and memo and edited them in my own words. Changes made: ______

## Responsibility

I am responsible for the final work in this repository.
