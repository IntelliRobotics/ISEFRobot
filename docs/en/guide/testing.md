# Paired trials and metrics

Decide what counts as success before opening the final test results. These are design suggestions. ISEF does not prescribe the example counts or thresholds on this page.

[Download the blank run log (CSV)](/ISEFRobot/downloads/trials.csv){ .md-button .md-button--primary }

## Pair the comparisons { #paired }

1. Define the start, timeout and end state. For pick-and-place, success might require leaving the object in the target region on time with no prohibited contact.
2. Separate development scenes from held-out test scenes. Tune on the development set. Freeze the configuration before evaluating the holdout.
3. For each combination of payload, friction and delay, run both variants from the same initial scene. Save seeds and the generated parameters. Implementations may consume random draws in different orders.
4. Give the baseline and candidate equal budgets. Choose repetition counts in advance based on variability and available resources. Record timeouts, instability and solver failures.

## Reading results { #metrics }

| Measure | Calculation or unit | Interpretation |
| --- | --- | --- |
| Success rate | Successes divided by trials | Give counts and denominators by scenario. |
| Collision rate | Episodes with collisions divided by episodes | Distinguish this from total contacts. Decide whether intended grasp contact counts. |
| Tracking error | Root mean square position error at matched times, mm | Identify frame, sample rate and trajectory alignment. |
| Completion time | Seconds, with median and spread | For successful episodes only, also report failures and the timeout. |
| Peak torque | Maximum absolute torque over time, N·m | Report limits per joint. Kinematics alone cannot predict the motor load. |

## Numerical example { #example }

Suppose two versions face the same 40 scenes. The baseline succeeds in 30, the revision in 34. Success rises from 75% to 85%, a difference of **10 percentage points**. These numbers are illustrative.

Totals alone cannot tell you which scenes improved. Inspect both the failures that became successes and the successes that became failures. Check whether the gain comes from one payload condition. Adjacent video frames from a single scene are not independent trials.

## What goes in a log? { #log }

Record one episode per row. Use `run_id` to locate it, `scenario` and `random_seed` to pair scenes, and `variant` plus model and controller revisions to identify changes. Log time step, payload, friction, delay and outcomes. Leave unmeasured values blank and explain in `notes`. Keep the `failure_mode` and trace path.

[Read CEDA’s delay experiment](../cases/ceda.md#results) · [Check your evidence against the rubric](judging.md)
