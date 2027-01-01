# CEDA · Coordinating two virtual drones

**2026 · ROBO039 · Aneesh Calyam**<br>
[Read the full project story](../projects/2026-robo039.md) · [ISEF abstract](https://abstracts.societyforscience.org/Home/FullAbstract?projectId=28536) · [First preprint](https://arxiv.org/abs/2605.09342v1) · [Revision](https://arxiv.org/abs/2605.09342v2)

## From a grid to an autopilot { #system }

In a grid, the task allocator dealt with new requests, hazard zones and actions that might fail. Next, PX4 software controlled two simulated X500 quadrotors to test whether the planned routes could actually be followed. This is software in the loop (SITL). Even with a functioning autopilot, these trajectories are simulated.

The ISEF abstract reports delivery completion above 85% in simulation. The chart below describes specific SITL conditions from a separate, coauthored preprint. Keep the two reporting contexts distinct. We found this finalist in neither of the [2026 international award lists](../resources.md#awards).

## Sensitivity to control delay { #results }

<!-- include: results -->

The mean delivery rate declined from about 94% under nominal conditions to 75% with a three-step delay, a difference of about **19 percentage points**. This makes latency worth investigating. With five runs per group, the means alone cannot establish statistical significance. The original error bars span the full range.

## Reading the figures { #reading }

| First preprint | What to look for |
| --- | --- |
| [Page 13, figure 8](https://arxiv.org/pdf/2605.09342v1#page=13) | Compare the method against alternative schedulers. |
| [Page 15, figure 10](https://arxiv.org/pdf/2605.09342v1#page=15) | Identify which measures degrade when one type of input is removed. |
| [Page 16, figures 11–13](https://arxiv.org/pdf/2605.09342v1#page=16) | Inspect the autopilot view, planned grid paths, simulated tracks and errors. |
| [Page 17, figure 14](https://arxiv.org/pdf/2605.09342v1#page=17) | Look for differences and spread under low battery, hazard and delay. |

!!! note "Keep the versions separate"
    The May 10, 2026 preprint uses two drones, matching the fair abstract. The October 30 revision uses five. The competition abstract lists one finalist. The related preprint has several authors and should not be treated as the student's submitted materials.

[Project record](index.md#p-28536) · [Design your own paired trials](../guide/testing.md)
