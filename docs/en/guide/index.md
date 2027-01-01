# From robot design to testable evidence

A simulator lets you change one design choice while keeping other conditions fixed. This guide offers research methods. For entry requirements, check the [competition rules](../rules/index.md).

## State the claim first { #claim }

Imagine an arm picking an item from a narrow shelf. Break a broad claim of improvement into questions that require different levels of modeling.

| Question | Evidence to start with | Still unproven |
| --- | --- | --- |
| Can the tip reach the target? | Link dimensions, joint ranges, forward and inverse kinematics | Clearing the shelf or lifting the item |
| Can it reach from the starting pose safely? | Continuous path checks, collision geometry and joint limits | Sufficient torque from a real motor |
| Can it lift the load on time? | Mass, inertia, actuator limits, contacts and trials under varied conditions | The same reliability on a physical shelf |

Start with the [two-link example](../index.md). Watch what happens just beyond the boundary, then open [model validation](model.md).

## Separate form from control { #matrix }

If both the links and controller changed, try all four combinations below. Match initial states, targets and evaluation budgets. If new hardware geometry requires retuning, allocate comparable tuning budgets and explain the constraint.

| | Original controller | Revised controller |
| --- | --- | --- |
| Original body | Baseline | Control change only |
| Revised body | Geometry change only | Both changes together |

If only the last combination improves, investigate an interaction between geometry and control. Neither change has yet shown an independent benefit.

## Choose a tool for the question { #tools }

- **Start with an analytical check.** If geometry provides an exact answer, use it as a reference independent of the simulator.
- **For contact and dynamics**, inspect the assumptions behind friction, gripping and torques. [MuJoCo documentation](https://mujoco.readthedocs.io/en/stable/) · [Isaac Sim documentation](https://docs.isaacsim.omniverse.nvidia.com/latest/).
- **For system execution**, reproduce interactions between control software and virtual equipment when interfaces, delays or scheduling matter. [CEDA case study](../cases/ceda.md) · [PX4 simulation](https://docs.px4.io/main/en/simulation/).

## Keep an evidence trail { #records }

Retain model configurations, a scenario manifest, a record per run, a reproducible failure and figures documenting input sources and limitations. Distinguish third-party models, documentation and demonstration data from measurements you made yourself.

[Design paired trials](testing.md) · [Prepare for judging](judging.md) · [Check required approvals first](../rules/forms.md)
