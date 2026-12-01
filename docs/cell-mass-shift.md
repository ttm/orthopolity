# Can newborn cell masses predict where a population holds its biomass?

29 November 2026. We used published measurements of 78 wild-type fission yeast
cells to calculate the first forecast from Section 6 of the [manuscript](paper.md).
One premise has an observable consequence within those 78 cycles. Median dry
mass in the last frame before separation was **50.28 pg**, compared with
**49.73 pg** predicted by doubling median birth mass. Testing the redistribution
of biomass requires new observations from independent populations.

## What the yeast cells predict

Odermatt and colleagues measured dry mass by combining quantitative phase imaging
with cell-volume measurements. Each column of their workbook follows one complete
cycle. The first observation is the frame in which the two daughters first appear
separate. We used the first mass in every column. The 78 birth masses range from
19.64 to 34.10 pg, with a median of 24.86 pg. The workbook gives no culture or
parent identifiers or rule for choosing a daughter to follow. We therefore give
each column equal weight and treat the resulting profile as a conditional forecast.
[Original study and workbook](https://elifesciences.org/articles/64901#fig2s3sdata2)
· [Extraction design and prior exposure](../data/cell-mass-shift/2026-11-28/odermatt-calibration-design.json)

| Dry mass per cell | Predicted share of population biomass under the measured birth distribution | Predicted share if all birth masses double in distribution |
|---|---:|---:|
| 16 to <32 pg | 36.46% | 0.00% |
| 32 to <64 pg | 63.37% | 36.46% |
| 64 to <128 pg | 0.17% | 63.37% |
| 128 to <256 pg | 0.00% | 0.17% |

The table gives **fractions of all dry mass**. All other prespecified bins,
including the tails, have zero predicted mass for these empirical birth values.
Consider cells weighing 64 to <128 pg. Under the model, doubling the birth
distribution raises their share from 0.17% to 63.37%. An independent census
would measure that share simply by adding the masses of cells in that interval
and dividing by total dry mass. The second column of predictions is hypothetical.
The actual persistence forecast will use the measured population before the change.
[Numerical predictions](../results/cell-mass-shift-2026-11-28/odermatt-calibration.json)

The comparison measure is logarithmic cell mass. Under common exponential
growth, symmetric conservative binary division and balanced asynchronous
sampling, a chronological birth mass $b$ contributes a unit-width interval
from $\log_2 b$ to $\log_2 b+1$ to the predicted biomass profile. For each
bin we average the length of its overlap with those intervals. This integrates
the model in Section 3.4 exactly for the measured birth sample, including its
tails. Multiplying every birth mass by two moves each contribution up one bin.
Variable birth mass produces the unequal shares shown here. [Cell-cycle derivation](cell-division.md)

## What could be checked immediately

The model implies that division masses and doubled birth masses have the same
distribution even when a particular cell grows by more or less than twofold.
We fixed this comparison in the local history after computing the birth-only
forecast and before extracting terminal masses. The two medians differed by
1.12%. Across all ranks, the mean absolute gap on a log2 scale was 0.0308
doublings, equivalent to a typical multiplicative discrepancy of 2.16% when
averaged geometrically. This compares the shapes as well as their centers.
[Recorded protocol](../data/cell-mass-shift/2026-11-28/terminal-mass-check.md)
· [Numerical result](../results/cell-mass-shift-2026-11-28/odermatt-terminal-check.json)

Agreement supports using twice birth mass as an approximation to this sample's
terminal mass distribution. Both measurements came from the same complete cycles,
and the last frame precedes separation. These data leave sister-by-sister equality,
the distribution of specific growth rates and the population biomass shares
unresolved. The 78 columns do not identify 78 independent cultures.

## Can a public archive supply the independent test?

| Source screened | Relevant measurements | Limit for this experiment |
|---|---|---|
| Odermatt et al., fission yeast | Individual wild-type birth dry masses. Figure 1C pools 2,345 density observations from 78 tracked cells. | Repeated density readings cannot supply an independent all-age dry-mass census. The Figure 3 mutant analysis selects cells by their later elongation during a temperature shift. [Study and source-data catalogue](https://pmc.ncbi.nlm.nih.gov/articles/PMC8221806/) |
| Oldewurtel et al., laboratory bacteria | Twenty steady-state files span two strains and five media. For one matching strain and medium, 54 tracks end just before division. | The methods exclude visibly constricting cells from all snapshots. The archive records mass and time but lacks parent–daughter links or recorded chronological births. Excluding late dividing cells removes biomass from the outcome. [Study](https://doi.org/10.1073/pnas.2021416118) · [Supplementary methods, p. 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC8364103.1/pnas.2021416118.sapp.pdf) · [Inspected archive](../data/cell-mass-shift/2026-11-28/oldewurtel-schema.json) |
| Zangle et al., mammalian cells | Division-selected tracking files contain dry mass and encoded sister pairs. | The tracks establish partitioning at selected divisions. They do not identify an unselected all-age census. The published method for suspension cells uses approximate daughter mass symmetry to identify divisions. [Study](https://doi.org/10.1371/journal.pone.0115726) · [Data](https://doi.org/10.5068/D1RP49) |
| Midtvedt et al., diatoms | Individual dry masses measured through division. | The documented unequal partition in the division assay would change the birth-to-population relation used here. [Study](https://doi.org/10.7554/eLife.79760) |

The most direct next acquisition is a fission-yeast dataset with **both**
chronological births and a random-field dry-mass census under each of two
balanced conditions. For existing images, the information to request is a
culture and field identifier, a timestamp and per-cell dry mass, lineage and
sister links for calibration fields, and all segmented cells in separately
sampled census fields, including dividing cells. The census can use one
prespecified time per independently grown culture. These records would let a
second team measure the population shares without using the model. The
wild-type archive alone supplies neither a second birth distribution nor either
independent census.

**Data inquiry for the yeast study's authors.** We used your 78 published
fission-yeast trajectories to predict how much dry mass an asynchronously
growing population holds in successive cell-mass intervals. To test that
prediction, do you have quantitative phase images or cell tables from
independent wild-type cultures that include all cells in a field at a given
time, including septated cells? Culture and field identifiers and a record of
how lineages were followed would let us distinguish an independent census
from repeated measurements. If you also have observations from a second
balanced condition with different birth masses, we could test whether the
biomass profile shifts as predicted. A wild-type baseline census alone would
already let us check the first forecast.

## Prospective comparison

1. Assign conditions A and B, the strain, acquisition period, biological
   replicate IDs, dry-mass calibration, quality exclusions and class edges before
   viewing population B. Use the 1, 2, 4, …, 256 pg edges and both tails for
   this fission-yeast follow-up. Collect births by following a random daughter
   at each division along stationary lineages. Check balanced growth, loss of
   cells, daughter partition and variation in specific growth rates using
   calibration cultures. A tree of every division gives different sampling weights.
2. Compare the entire birth distribution in B with twice the one in A. Give
   biological replicates equal weight. For this design the allowed mean absolute
   difference in ordered log2 masses (Wasserstein distance) is 0.05 doublings.
   This choice bounds the resulting difference in the **predicted** binned shares
   by 0.05 in total variation. Two unit intervals shifted by $d$ have total
   variation at most $|d|$, and averaging and binning cannot increase that bound.
   The empirical distance still has sampling uncertainty. Check the distance and
   sensitivity to culture and measurement error before assigning a near-doubling.
3. Freeze three forecasts for population B. These are the integrated profile from the B
   births, the A **observed** snapshot with each mass doubled and re-binned, and
   the A observed shares carried forward (persistence). First check that the A
   birth-based forecast is within 0.10 total variation of the independent A
   census. Require the doubled and persistence forecasts to differ by at least
   0.25 total variation before opening B. Poor agreement at A or weak separation
   is reportable at this stage.
4. Compare all three with the same held-out B cultures. Total variation is half
   the sum of absolute differences in bin shares. For a planned eight independent
   B cultures, count one as successful if **both** biological forecasts are
   within 0.10 total variation and each improves on persistence by at least 0.05.
   The proposed replication criterion is seven of eight. Report every error and
   paired improvement, including failures. These thresholds are design choices
   for this follow-up. Identify uncertain comparisons if mass calibration or
   culture variability changes the decision. Success would support the
   redistribution prediction in these populations. Any mechanism producing a
   common twofold rescaling would give the same shift.

## Reproduce or score

`make cell-mass-shift PY=python3.11` regenerates both pilot results from the
checksummed workbook in `build/reproductions/cell-mass-shift/`.

**If only the baseline census arrives**, confirm from its sampling records that
it comes from independent wild-type cultures under the original condition and
covers the full cell cycle, including septated cells. Preserve the source table
and the mapping from cells and fields to cultures. Prepare one row per cell
with columns `replicate_id,cell_id,mass_pg`, where a replicate is a biological
culture. Check the published forecast directly with this table.

```sh
python3 experiments/run_cell_mass_shift.py score-yeast-baseline --snapshot-a snapshot-a.csv --output baseline-comparison.json
```

This comparison uses the published bin edges and predicted shares, including
the 63.37% forecast for the 32 to <64 pg interval. The numerical criterion
applies to the whole profile. Step 3 above specifies a total variation distance
of at most 0.10 between the predicted shares and the mean observed shares,
giving each culture equal weight. Report the individual culture results as
well. One culture can check the prediction once. Testing the shift requires a
second condition.

**For the two-condition test**, prepare four distinct CSV samples. Each has the columns
`replicate_id,cell_id,mass_pg`. Replicate IDs must identify actual, distinct
cultures across the four samples. The scoring command checks the SHA-256 digest
recorded when the forecast was frozen (set `FORECAST_SHA256` below to that digest).
It returns per-culture errors and the
numerical decision under the eight-culture rule. Biological eligibility and
measurement uncertainty still require separate assessment.

```sh
python3 experiments/run_cell_mass_shift.py freeze --edges-pg 1 2 4 8 16 32 64 128 256 \
  --births-a births-a.csv --births-b births-b.csv --snapshot-a snapshot-a.csv --output forecast.json
python3 experiments/run_cell_mass_shift.py score --forecast forecast.json --forecast-sha256 "$FORECAST_SHA256" \
  --snapshot-b held-out-snapshot-b.csv --output comparison.json
```
