# Can one structure produce two target shapes?

**2025 · ROBO008T · Alexander Reimer and Matteo Friedrich**<br>
[Read the full project story](../projects/2025-robo008t.md) · [ISEF abstract](https://abstracts.societyforscience.org/Home/FullAbstract?projectId=26107) · [Author's figures](https://alexreimer.de/en/projects/mnns/summary/) · [Simulation code](https://github.com/Alexander-Reimer/Simulation-of-MNNs) · [Earlier paper in German](https://github.com/Alexander-Reimer/Simulation-of-MNNs/blob/paper/2024/JuFo_bundesweit/main.pdf)

## Why this matters for mechanical design { #value }

The students studied mechanical neural networks. In a repeating pattern of springs, can a single set of stiffness values give two desired responses to different forces? A compliant gripper faces a related problem when it must deform under one load while maintaining performance under another.

The authors explicitly called for physical validation of their new findings. This is evidence for structural simulation, not a whole robot. The project was an ISEF finalist. We found no matching listing in the [2025 Grand Awards](https://www.societyforscience.org/press-release/regeneron-isef-2025-full-awards/) or [Special Awards](https://www.societyforscience.org/press-release/regeneron-isef-2025-special-awards-winners/).

## Reading the figures { #figures }

1. Open the [before-and-after illustrations](https://alexreimer.de/en/projects/mnns/summary/). Compare the initial and optimized structure for the same target.
2. Compare targets. Does a single configuration approach both desired responses under different forces?
3. Check the error definition in the repository. The students used mean squared error for shape and resonance performance and compared optimization methods.
4. Look for the negative result. One optimizer performed substantially worse than expected from prior work, identifying a software or modeling question to investigate.

## Applying the lesson { #application }

For a compliant mechanism, retain parameter tables for both versions. Apply identical boundary conditions and input forces. Overlay target and deformed outlines at the same scale. Try loads held out of optimization and check whether the error grows. Without measurements, restrict the claim to the predicted response.

[Project record](index.md#p-26107) · [Validate model assumptions](../guide/model.md#validation)
