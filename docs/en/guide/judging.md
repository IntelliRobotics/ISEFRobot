# Engineering judging and interviews

The [official ISEF rubric](https://www.societyforscience.org/isef/grand-award/criteria/) assigns points in five areas. The scores below are official. The questions are prompts for reviewing a simulation project.

## Engineering rubric · 100 points { #rubric }

| Area | Points | Evidence to look for |
| --- | ---: | --- |
| Problem | 10 | Who needs the design, where will it operate, and what are its criteria and constraints? |
| Methods and design | 15 | Which mechanisms or algorithms were considered? Why use this model? |
| Construction and testing | 20 | What does the prototype implement? Where are the repeated trials across conditions? |
| Creativity and potential impact | 20 | What is new, who might benefit and what physical validation remains? |
| Presentation | 35 | Poster 10 and interview 25. Can you explain the plots, limitations and independent contribution? |

## Explain the evidence { #questions }

- **Why trust this model?** Show a boundary you can calculate independently, then identify parameters that are estimates.
- **What if the environment changes?** Use held-out tests. Show both successes and failures and explain whether competing methods saw identical conditions.
- **Which failure taught you most?** Select one trace that helps locate the cause. Mark the key observation before failure and discuss alternative explanations.
- **What did the student do?** Separate existing models, mentor support and AI assistance from student code or derivations. Every teammate should understand the whole project.

## Limit the claim { #scope }

A simulation can support lower error for one design within the tested scenes and parameters. To discuss real hardware, account for joint play, sensor bias, actuator saturation and contact error. Identify what remains unknown without measurements.

[Check the offline demo](../rules/display.md) · [Inspect project sources](../cases/index.md)
