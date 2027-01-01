# DroneSuite · Navigating without a prior map

**2026 · ROBO040T · Satyaki Maitra and Harshil Shah**<br>
[Read the full project story](../projects/2026-robo040t.md) · [ISEF abstract](https://abstracts.societyforscience.org/Home/FullAbstract?projectId=28387) · [Team update during the fair month](https://activeinference.institute/newsletter/2026-may/) · [Later presentation](https://activeinference.institute/video/applied-active-inference-symposium-2026-talk-17/)

## What was complete at the fair? { #evidence }

Without satellite positioning or a prior map, a drone must decide where to move as it explores. The abstract reports thousands of episodes across two simulators. In their May 2026 update the team described completed work in MockSim and Microsoft AirSim, with Gazebo and real hardware as further directions. Search the newsletter for **DroneSuite**.

This is a close match to a simulation-based finalist project. The team's first place was at a local fair. We found no matching booth ID in the international [2026 Grand Awards](https://www.societyforscience.org/press-release/regeneron-isef-2026-full-awards/) or [Special Awards](https://www.societyforscience.org/press-release/regeneron-isef-2026-special-awards-ceremony/).

## What happens during a decision? { #system }

| Stage | Project approach | Evidence worth showing |
| --- | --- | --- |
| Perception | LiDAR and depth observations | Raw observations and a map of traversable space |
| Memory | Spatial information updates as the drone explores | Maps at successive times |
| Planning | Weighing exploration against progress toward the goal | Candidate paths and the chosen waypoint |
| Execution | Low-level control of the virtual quadcopter | Simulated track, collisions and elapsed time |

## Why the rates do not add up { #results }

| Simulator | Completion rate | Collision rate |
| --- | ---: | ---: |
| Microsoft AirSim | 100% | 2% |
| Custom MockSim | About 99% | 7% |

The abstract reports different events. Arriving does not imply a collision-free trip. The abstract gives no episode-level joint distribution. Avoid inferring an exact collision-free completion rate from the table alone.

For your own trials, record arrival and collision separately, then count episodes that meet both criteria. The team later called the research **VAMAI**. The linked presentation is a follow-up talk, not footage of the fair booth.

[Project record](index.md#p-28387) · [Metrics and blank log](../guide/testing.md)
