# Terminal mass check for the yeast trajectories

Specified 29 November 2026 after the [birth-only calibration](odermatt-calibration-design.json).
The baseline birth distribution and its predicted population profile were known.
The source describes approximately exponential average mass growth. The published
time grid spans zero to one for all 78 cells. The last mass values have yet to
be extracted for this check. This is a retrospective diagnostic on the same
complete cycles, separate from a held-out population experiment.

Under stationary chronological sampling and symmetric division, the distribution
of division mass equals the distribution of twice birth mass. Individual cells
can grow by different factors. For every published trajectory, take the measured
dry mass (pg) at its final time, the last frame before daughter separation. Use
all 78 columns, require aligned positive masses at every recorded time and keep
the frame values as measured. The mass change between the last frame and division
is unknown.

Report median terminal mass, the ratio of median terminal mass to twice median
birth mass, and the one-dimensional Wasserstein distance between the empirical
distributions of log2 terminal mass and log2 twice birth mass. Equal weights
give the mean absolute difference between ordered log masses. As an interpretive
scale for this pilot, a distance of 0.10 doublings corresponds to a geometric
mean multiplicative discrepancy of about 7%. This is a descriptive distance
on these trajectories. The missing culture identifiers, completion-based sampling
and uncertainty in the time of division preclude an inferential verdict on
division symmetry. No population snapshot is used.
