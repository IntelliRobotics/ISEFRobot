# Model validation

What a model can answer depends on what it includes. Check implementation against a known result first, then examine how closely its assumptions reflect the intended use.

## Worked example · Two links { #example }

The [teaching model on the home page](../index.md) is a planar arm. Two freely rotating joints connect links of 280 mm and 220 mm. The shoulder is the origin. Target height is 110 mm. This model omits self-collision, joint stops, inertia and motor limits.

At horizontal position x, the shoulder-to-target distance is **d = √(x² + 110²)**. Folding or extending the links gives the absolute difference and sum of their lengths. The target is geometrically reachable when **60 mm ≤ d ≤ 500 mm**.

| Target x | Shoulder distance | Expected outcome |
| --- | --- | --- |
| [390 mm](/ISEFRobot/en/?x=390) | About 405.2 mm | Inside |
| [487 mm](/ISEFRobot/en/?x=487) | About 499.3 mm | Near the outer limit |
| [488 mm](/ISEFRobot/en/?x=488) | About 500.2 mm | Just outside |
| [560 mm](/ISEFRobot/en/?x=560) | About 570.7 mm | Beyond full extension |

The largest x is √(500² − 110²), about 487.75 mm. Open a value in the table to try it. When the target is unreachable, the arm points toward it at full extension. The orange marker stays at the requested position. Only one elbow configuration is shown.

!!! tip "Test the boundary"
    If x = 488 mm passes, check units, target height and rounding. Compare unrounded values before formatting for display. The numbers here are geometric calculations, not student experimental measurements.

## Verify the implementation { #verification }

1. Can you check the fully extended length, folded distance and a known endpoint by hand?
2. Feed the inverse solution back through forward kinematics. How large is the residual? Are unreachable requests recorded as failures?
3. For a dynamics model, reduce the time step and look for substantial changes. Record the physics step and controller update rate separately.

## Validate the assumptions { #validation }

| Parameter | Evidence and checks |
| --- | --- |
| Mass and inertia | Compare component specifications, CAD estimates or a documented reference model. Identify frames and units. |
| Actuators | Distinguish ideal position commands from speed and torque limits. Count saturation events. |
| Contact and friction | When a precise value is unavailable, justify a range, sweep it and look for reversals in the conclusion. |
| Perception and latency | Increase noise and delay separately, keeping initial conditions paired. Locate the region where performance declines. |

Matching trends in two simulators can support implementation consistency. Without independent measurements, limit your claim to the modeled conditions. [Next, design a test](testing.md).
