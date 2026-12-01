# Orthopolity: a general law of resource allocation

**A proposed natural law, its mechanisms and its empirical limits**

> Research manuscript, revised 1 December 2026.

## Abstract

A group with twice as much per person needs half as many people to hold
the same total. This is how equal shares across groups can coexist with
inequality among individuals. We propose *orthopolity* as a natural
tendency toward equal resource across groups of equal width on a
specified scale. The scale matters. Equal biomass per doubling of body
mass predicts different numbers of organisms than equal biomass per gram.
We show how exchange can produce equal shares and how changing the rules
can change the outcome. In an experiment, reassigning one worker to the
smallest jobs increased their share of completed multiplications to 79.0%.
The prediction from independently measured job costs and worker counts was
78.8%. An attempt to predict how algae would share nitrogen after a pulse
did no better than using the old shares. We give a further prediction for
the fraction of yeast biomass in a fixed mass range that an independent
census can test.

## 1. How equal group totals can produce inequality

Imagine fifteen people with 32 coins. Eight people have one coin each,
four have two each, two have four each, and one person has eight. If we
group people by how many coins they have, every group holds eight coins.

$$8\times1=4\times2=2\times4=1\times8=8.$$

The richest person holds as much as the eight poorest combined.
On every doubling of wealth the group is half as large. That inverse
relationship is a simple power law.

![Different object counts, equal class resources](figures/orthopolity-explanation.png)

*Figure 1. Each block is one person. Its height is the number of coins
they hold, shown as size $k$ and resource $q=k$ in the figure. Every stack
contains eight coins. The amounts per person double from stack to stack,
so the four groups are equally spaced on a log scale.*

We call this equal allocation across size classes *orthopolity*. The
**proposed natural law** is that systems tend toward equal amounts of a
resource in classes of equal width on a scale set by the system. For
example, biomass is the combined mass of living organisms. We can ask if
each doubling of body mass holds the same biomass (*log-orthopolic*) or
if each one-gram interval holds the same biomass (*linear-orthopolic*).
The rule for measuring the widths of the classes is the *reference
measure*. The same total of 32 coins could be divided many ways. To
predict eight coins per group in a real system, we need a process that
produces that allocation on a scale we can specify in advance. In one
model of plankton, growth, division and predation produce nearly equal
biomass per logarithmic size class (Cuesta et al., 2018).

The link to inequality matters when the resource is wealth (Fabbri and
Oliveira Jr., 2017, and Fabbri, 2024). Power laws are often used to describe
concentration. For example, Klass et al. (2006) fitted one to historical
lists of the wealthiest Americans. A fit tells us how quickly the number
of people falls as wealth rises. To find out why, we need evidence about
how people acquire and pass on wealth. In one model, differences in what
people earn on their investments produce a power law among the wealthiest.
Taxes and chances for people to move between wealth groups can change
that distribution (Benhabib et al., 2011).

If the processes that concentrate wealth keep operating after a
redistribution, inequality can build up again. Keeping it lower can
require sustained effort and resources, either to counter those processes
or to change the rules that drive them. To test an orthopolic explanation
in an economy, we would have to name the resource and the reference
measure and predict how the distribution responds to a specific change.

Section 2 derives what equal shares predict on different scales. Section 3
shows how physical processes can create or disrupt those shares. Section 4
uses a worker reassignment and other observations to test predictions.
Section 5 explains why a random process can yield unequal shares and why a
specified mechanism can still fail. Section 6 asks what would test the
proposal in two settings. One is the distribution of matter across halos,
which are clumps of matter held together by gravity. The other is the
distribution of biomass across yeast cell masses.

## 2. What equal shares predict

### 2.1 Start with one group

A bag contains 800 grams of apples. If the apples average 100 grams
each, there are eight. In general, let $R$ be the total resource, $N$
the number of objects and $q$ the mean resource per object. Since
$R=Nq$, the count is $N=R/q$.

For a size interval of width $w$, divide both sides by $w$ to get
$N/w=(R/w)/q$. In words, the count per unit of width is the
resource per unit of width divided by the resource per object.
Orthopolity predicts that $R/w$ stays the same across the chosen
range. For equally wide classes, twice as much resource per object
then means half as many objects.

### 2.2 A gram and a doubling are different widths

For organisms of body mass $k$ grams, each organism contributes $k$ grams
to the total biomass. To find the count per gram of interval width, start
with the biomass in a narrow interval and divide by $k$ and by the
interval's width in grams.

- **Equal biomass per gram.** Each small interval of width $dk$ grams has
  biomass proportional to $dk$. Divide by $k$ to get the count, then by
  $dk$ to get the count per gram. The result is proportional to $1/k$.
- **Equal biomass per doubling.** Both 1 to 2 grams and 2 to 4 grams
  cover one doubling, even though their widths in grams differ. The
  logarithmic width from $k$ to $k+dk$ is the logarithm of their ratio,
  $\ln(1+dk/k)$. For a small interval this is approximately $dk/k$.
  Its biomass is proportional to $dk/k$. Again divide by $k$ and by
  $dk$. The count per gram is now proportional to $1/k^2$.

The extra factor of $1/k$ comes from measuring intervals in grams after
having assigned resources by logarithmic width. If the resource per
object grows as $k^\alpha$, divide by $k^\alpha$ in place of $k$.
The exponent $\alpha$ describes how fast the resource grows with size.
The logarithmic case still has the extra factor of $1/k$.

| Reference measure | Equal resource per | Count per unit of linear size |
|---|---|---|
| Linear-orthopolic | Equal increments of size | Proportional to $k^{-\alpha}$ |
| Log-orthopolic | Equal ratios of size | Proportional to $k^{-(\alpha+1)}$ |

*Table 1. Equal shares on two scales imply different count densities.
When the resource is body mass itself, $\alpha=1$.*

### 2.3 Say when equality should appear

Give all 32 coins to one of four groups chosen at random, with each group
equally likely. Each group gets eight coins on average over many draws.
On any one draw, three groups get nothing. An equal average can tell us
little about a single observation. A test must say whether it predicts
equality in a snapshot, over time, or across repeated cases.

### 2.4 Predict a change before looking for it

A change in access or in cost can change the number of objects in a
group. In Section 4.2, moving a worker changes how much processor time
each job size is expected to get. The measured time per job then tells us
how much work each group can complete.

Costs can also change when the objects themselves change. A square plate
of side length $k$ has area $k^2$. If thickness is proportional to $k$,
mass is proportional to $k^3$ for a fixed material. If thickness is fixed,
mass is proportional to $k^2$. Equal mass across logarithmic intervals of
side length then predicts a count per unit of side length proportional
to $k^{-4}$ in the first case and $k^{-3}$ in the second, by Table 1.

Choosing a cost after seeing the counts suggests what to measure next.
For a test, specify the resource, the class widths, the range and the
time period before looking at the counts. Measure access or cost
independently. Use those measurements to predict what happens in a
second condition, where a competing explanation predicts a different
result. Decide how much error to allow before checking the prediction.

## 3. What makes the shares equal or unequal?

### 3.1 When does exchange lead to equal shares?

![Equalization, a specified constraint, and recovery](../results/class-exchange-presentation/class-exchange.png)

*Figure 2. Simulation of exchange among 24 size classes of equal logarithmic
width. In panel a, equal transfer rates produce a flat profile. A bias
toward intermediate sizes produces a peak. Panel b divides each resource
share by the resource per object, giving fewer objects where each one costs
more. In panel c, flow away from the peak balances the added flow toward
it. Panel d tracks the distance to the new equilibrium after each change.
Time is measured in units of the slowest decay time in each phase. Dashed
lines show the upper bounds on the remaining distance.*

Take two size classes that each span one doubling, such as 1 to 2 and
2 to 4. Together they hold 12 units of a resource. Suppose each class
sends 10% of its stock to the other every minute. The class with more
sends more, so the gap shrinks. When the flows match, the two classes
each hold 6 units.

Now double the fraction sent from the first class and leave the other
rate as it was. Call the two stocks $R_1$ and $R_2$. The new flows
balance when $2R_1=R_2$. The second class must hold two thirds of the
total, so the division is 4 units and 8 units. Restore equal transfer
rates and the stocks return toward 6 and 6.

The exchange rule gives log-orthopolic shares when the classes have equal
logarithmic widths and the rates are symmetric. A bias in the rates sets a
different division of exactly the same total. This mechanism therefore
predicts both a departure and what happens when its cause is removed.
Supporting S3.1 derives the rule for many classes (Levin and Peres, 2017).

### 3.2 Does a larger shell hold more light?

Imagine a steady source that emits 300 joules per second into empty
space. Light travels straight outward. A spherical shell one light-second
thick contains one second's worth of light, or 300 joules. This holds at
any distance from the source. A wider shell holds more because the light
takes longer to cross it. In general, let $L$ be the energy emitted per
second, $c$ the speed of light and $w$ the shell thickness. Multiply the
incoming energy per second by the crossing time $w/c$:

$$\text{Energy in the shell}=L\frac{w}{c}.$$

Now put a uniform absorbing medium in the light's path. If each metre
transmits half of the arriving power, two metres transmit one quarter.
A thin shell there holds about one quarter of the light energy that a
transparent shell of the same thickness would hold. The rest of the
energy has gone into the absorbing material (Condon and Ransom, 2016).

In this case the energy in light is linear-orthopolic in radius
for transparent space. A measurement of absorption predicts a
departure on the same radial scale.

### 3.3 Why do some vibrations have less energy?

A mode is one independent way for a system to oscillate. A tuning fork
and a string can each have several modes. For a classical harmonic mode
at temperature $T$, the energy has two parts, one for displacement and
one for momentum. Each averages $k_{\mathrm B}T/2$, where $k_{\mathrm B}$
is Boltzmann's constant. Adding them gives the same mean energy,
$k_{\mathrm B}T$, for every mode.

For light, the extra energy comes in packets of size $h\nu$, where $h$
is Planck's constant and $\nu$ is the frequency. If a packet costs
much more than the thermal energy scale $k_{\mathrm B}T$, that mode
rarely gains even one packet. If the packets are small on that scale,
the mean approaches the classical value (Planck, 1901, and Tong, n.d.).

Here the reference measure counts each mode once. Classical equilibrium
gives equal mean energy on that measure. Increasing the energy required for
one packet explains why equality breaks down. Supporting S3.3 and S3.4
give the full calculation and an example from the microwave background.

### 3.4 How can birth masses predict a population's biomass?

Suppose cells all grow at the same percentage rate, split into equal
daughters and do not die. Assume the distribution of cell masses is
stable even as the population grows.

1. **Count time along one line of descent.** At the same percentage
   growth rate, a cell takes as long to grow from 24 to 48 as from 48 to
   96, if both intervals lie within its growth cycle. Each doubling takes
   the same time.
2. **Find which cycles reach a given mass.** Count births up to that mass
   and subtract divisions up to the same mass. A daughter has half the
   parent's final mass. When the birth distribution is stable along the
   lineage, the distribution of division masses is therefore the birth
   distribution multiplied by two. This lets us count the crossings
   using only the births. For that calculation we give each birth a
   one-doubling interval starting at its birth mass. A particular cell
   can divide at more or less than twice its own birth mass.
3. **Convert time into a biomass share.** Picking a unit of biomass
   makes a cell twice as likely to be chosen if it has twice the mass.
   Equal percentage growth preserves these sampling weights. At each
   division, choosing either equal daughter with probability one half
   preserves them again. Thus the time spent in a mass class along a
   typical lineage gives the biomass share in that class (Genthon, 2022).

If all births have the same mass, this model gives equal biomass per
equal logarithmic interval across that doubling. If birth masses vary,
some intervals are crossed more often than others and can hold more
biomass. Section 6.2 uses measured births to predict those differences.

## 4. What the tests found

When we moved one worker from a large job size to a small one, the smallest
jobs rose to 79.0% of completed multiplications, close to the predicted
78.8%. In a separate experiment, our model did no better at predicting how
algae divided nitrogen after a dose than assuming each group kept its
previous share.

### 4.1 A pattern that repeated

In 2024, three ranks of LifeVantage sales consultants earned nearly equal
total commissions. We picked those ranks and predicted that each would
receive one third of their combined commissions in 2025. The shares were
33.93%, 32.13% and 33.94%. The third rank had about one quarter as many
paid consultant-months as the first, with about four times the average
commission per paid month. A paid consultant-month is one month in which
one consultant earned a commission at that rank. The comparison gives
each rank one unit of weight. Across all 15 ranks, total commissions
varied widely.
[Income disclosure, p. 2](https://cdn.lifevantage.com/wp-content/uploads/sites/1/2026/02/27121010/260226.01-US-EN-Income-Disclosure-Statement.pdf) and [two-year comparison](https://github.com/ttm/orthopolity/blob/78fcfc7247400702ccdb57c593dfcb6380849cd0/docs/tv-distribution-evidence.md).

The next test changes how a resource is used so that two explanations
predict different results.

### 4.2 Predicting what happens when one worker moves

Five workers shared processor time as Python threads. They could execute
Python code only one at a time. Each started with a different size of
square matrix to multiply. Each side was 1.5 times
as long as the preceding one, so the five size classes had equal widths
on a logarithmic scale. With one worker at each size, equal time per
worker would give equal time per size class, a log-orthopolic allocation.

We moved the worker on size 81 to size 16. The smallest class now had two
of the five workers. Equal time per worker predicts **40%** of processor
time for that class. Equal time per active size class predicts **25%**
because four classes still had work.

We predicted the share of completed jobs before running the test. Imagine
dividing 100 milliseconds of processor time. If each worker gets the same
time, each gets 20 milliseconds. Size 16 gets 40 milliseconds, and sizes 24,
36 and 54 get 20 each. Size 81 gets none. Divide the predicted time at
each size by the time one job takes, measured earlier in separate runs.
For size 16, that gives $40/0.2965$, or about 134.91 jobs using the rounded
times below.

| Matrix side length | Predicted time (ms) | Measured time per job (ms) | Predicted jobs |
|---|---:|---:|---:|
| 16 | 40 | 0.2965 | 134.91 |
| 24 | 20 | 0.7972 | 25.09 |
| 36 | 20 | 2.3520 | 8.50 |
| 54 | 20 | 7.2445 | 2.76 |
| 81 | 0 | 22.8025 | 0.00 |
| All sizes | 100 | n/a | 171.26 |

*Table 2. Jobs predicted per 100 milliseconds of processor time after the
move. Fractional counts are estimates of a rate. The calculation treats
time spent on unfinished jobs and overhead as small.*

Add the five predicted job counts to get 171.26. Divide the count for the
smallest size by this total:

$$\frac{134.91}{171.26}\approx 0.788.$$

The smallest matrices therefore account for **78.8% of predicted
multiplications**. They accounted for **79.0% of observed multiplications**.
In both the multiplication experiment and a second workload, the change in
each size class's share of processor time was within 0.78 percentage points
of the equal-worker prediction. The result supports equal time per worker
on this computer. The measured cost per job then explains why the smallest
matrices accounted for so many completions.
[Intervention report](https://github.com/ttm/orthopolity/blob/78fcfc7247400702ccdb57c593dfcb6380849cd0/docs/dimensionality-intervention.md).

### 4.3 Why the model missed the changes after a nitrogen pulse

Wojcik et al. (2025) added nitrogen to vessels containing three groups
of algae. The forecast asked what fraction of the nitrogen in the algae
each group would hold afterward, with each group counted as a class.
We used measurements of how much carbon and nitrogen a given cell
volume contains, taken from cultures grown separately. The model
started from each group's share before the dose. It assumed carbon
would matter more after adding nitrogen, so the group that needed the
most carbon for each unit of nitrogen would lose share. Each group's
other access to resources stayed fixed in the model.

Across 12 test vessels, carrying forward the shares from before the dose
predicted about as well as the model. After seeing the results, we tried
letting the relative weights of carbon and nitrogen vary freely.
Even then, 17 of 36 observations across vessels and days fell outside
the changes the model could produce. Section 5 explains what this
result rules out.

### 4.4 Where else did the predictions help?

- **Other cultures.** Separate cultures of small and large *Dunaliella*
  cells reached similar total cell volumes, even though the large cells
  were about ten times larger. The comparison leaves open which resource
  limited growth. For *E. coli*, the cell-cycle model predicted mean
  length better than using the tracked lengths directly. It predicted
  their spread less well and missed the requirement to improve both
  (Malerba et al., 2018, and Gangan and Athale, 2017).
- **Speech and words.** Predicting speech duration from a common rate of
  information transfer worked better across language families than
  predicting from a common rate of syllables. For written words,
  estimating cost from letters and sounds improved on letter counts.
  Past word frequencies still predicted better (Coupé et al., 2019,
  and Piantadosi et al., 2011).
- **Earthquakes, flares and lakes.** These comparisons used logarithmic
  size intervals. The aftershock and flare estimates supported neither
  proposed explanation, and the lake comparison left practical agreement
  with the prediction undecided. Two other earthquake comparisons stopped
  because the available observations could not support the planned tests.
- **Competition and transport.** Accounting for competition for places to
  bind improved forecasts of gas uptake. Allowing for the shape of grains
  and their interaction with channel walls helped some flow forecasts.
  For dye moving through a membrane and for vibrations of a heated beam,
  the models gave little improvement over simple comparisons (Wedler et
  al., 2024, Deal et al., 2026, Benstead et al., 2026, and Fontana and
  Bellon, 2023).

The supplement (S5) gives the calculations, competing predictions and
uncertainty for these comparisons. In some published studies we knew the
authors' summaries before setting aside observations to test a numerical
prediction. The [run registry](https://github.com/ttm/orthopolity/blob/78fcfc7247400702ccdb57c593dfcb6380849cd0/docs/run-registry.md)
records what information was available and how each test was scored.

## 5. Why equal shares can fail

Take a 4 kg rod with the same mass per centimetre along its length.
Choose a cut at random, with equal probability per centimetre.
The mass of either piece then has equal probability per kilogram
between 0 and 4 kg.
Compare two ranges, 1 to 2 kg and 2 to 4 kg. Both span one doubling.

- A piece lands in the 1 to 2 kg range with probability one quarter.
  It weighs 1.5 kg on average when it lands there. The two pieces
  contribute an expected mass of $2\times(1/4)\times1.5=0.75$ kg to
  that range.
- A piece lands in the 2 to 4 kg range with probability one half.
  It weighs 3 kg on average there. The two pieces contribute
  $2\times(1/2)\times3=3$ kg to that range.

The larger range gets four times the mass of the smaller on average.
The uniform cut gives equal mean mass to the left and right pieces,
while sorting those same pieces by mass gives unequal shares per doubling.

An experiment can also reject a proposed explanation for a departure.
The algae model in Section 4.3 allowed carbon and nitrogen to matter
in any proportion. It still could not produce some of the shifts seen
after the nitrogen pulse. The model held each group's access fixed and
used nutrient requirements measured in separate cultures. Measuring those
requirements and losses to grazers in mixed cultures would let us make a
new prediction for a separate pulse.

## 6. What would test the proposed law?

### 6.1 Does each doubling of halo mass hold the same amount of matter?

A halo is a clump of matter held together by gravity. At a given time,
we can sort halos into intervals that each span one doubling of halo
mass. Our **cosmological conjecture** is that these intervals hold about
the same total mass over some finite range. In one possible explanation,
matter moves from one class to the next as halos grow. The mass in a
class equals the rate at which matter enters it times the time it spends
there, in steady flow with no sources or sinks inside the class. If those
two quantities are the same in each class, the allocation is log-orthopolic.

We checked whether the growth was gradual enough for that calculation
in three snapshots of the gravity-only simulation TNG50-4-Dark. About
1.3% of the particles with a halo at both ends of each interval saw their
halo mass at least double or fall by at least half. Those particles
accounted for 75% and 85% of the inferred crossings of class boundaries
in the two intervals. Large jumps dominated the measured crossings,
so we stopped the forecast based on gradual growth. This leaves the
proposed allocation open.

### 6.2 Can newborn cells tell us how much biomass is in larger cells?

We predict that fission yeast cells weighing **32 to under 64 picograms
(pg) hold 63.37% of the population's dry mass** under the conditions
used to measure 78 birth masses (Odermatt et al., 2021). The prediction
uses the assumptions in Section 3.4. The table identifies neither
individual cultures nor family relationships, so we treat the birth
measurements as a representative sample of a lineage for this calculation.

For each birth mass, draw an interval from that mass to twice that mass
on a logarithmic scale. A cell born at 24 pg contributes an interval
from 24 to 48 pg. It overlaps the target range from 32 to 48 pg. Divide
the logarithmic width of that overlap by the full width of the interval:

$$\frac{\ln(48/32)}{\ln(48/24)}\approx 58.5\%.$$

Repeat the calculation for each birth and average the 78 fractions
to get 63.37%. The nearby predictions are 36.46% for 16 to under
32 pg and 0.17% for 64 to under
128 pg. To test the full prediction, weigh cells from independent cultures
grown under the same conditions, including dividing cells. In each
culture, sum the masses in each range and divide by the total mass.
Average those shares across cultures. For each range, find the absolute
difference between the prediction and the observed share. The baseline
passes if half the sum of those differences is at most 0.10.

A second test asks if the biomass moves as predicted when the whole
birth distribution shifts. If every birth interval moves up one
doubling, the predicted 63.37% moves to 64 to under 128 pg. Compare
forecasts from the new births and from doubling the masses in the
first census with the alternative that the population keeps its old
shares. Both forecasts of a shift must be accurate and beat that
alternative. [Dated forecast and scoring rule](https://github.com/ttm/orthopolity/blob/339c7c8f908d6df2bd0156e25051c084c449640a/docs/cell-mass-shift.md).

### 6.3 What would make the case for a general law?

A broad test needs more than an observed power law. In each system,
specify the resource and the reference measure in advance. Measure
what could cause the shares to change and predict the result against a
plausible alternative before looking. If the assumptions hold and
the forecast misses the stated tolerance, that counts against the
proposed mechanism. If different systems repeatedly pass such tests,
there is a case for the broader tendency proposed here.

## Data and code availability

The [study repository, revision 78fcfc7](https://github.com/ttm/orthopolity/tree/78fcfc7247400702ccdb57c593dfcb6380849cd0)
holds code, inputs and results for Sections 2–5 and the halo analysis.
The [run registry](https://github.com/ttm/orthopolity/blob/78fcfc7247400702ccdb57c593dfcb6380849cd0/docs/run-registry.md)
records how each forecast was made and tested.
The [supporting material](https://raw.githubusercontent.com/ttm/orthopolity/78fcfc7247400702ccdb57c593dfcb6380849cd0/docs/supporting-material.pdf)
gives extended derivations (S1–S3), exploratory and forecast studies
(S4–S5), and the halo analysis (S6). Run `make all` to verify inputs and
rerun the core analyses, or `make registry-verify` to check the registry.

The microwave example in Supporting S3.4 uses
[NASA's FIRAS reconstruction](https://lambda.gsfc.nasa.gov/product/cobe/firas_monopole_spect.html)
(Fixsen et al., 1996).
Bacterial measurements come from figures in Gangan and Athale (2017).
The [halo replay instructions](https://github.com/ttm/orthopolity/blob/78fcfc7247400702ccdb57c593dfcb6380849cd0/docs/cosmic-transport-development-results-2026-11-22.md)
list the 27 IllustrisTNG files (Nelson et al., 2019a,b, and Pillepich et al.,
2019). The [data notices](https://github.com/ttm/orthopolity/blob/339c7c8f908d6df2bd0156e25051c084c449640a/data/NOTICE.md)
record access and reuse terms. The 2017 manuscript was supplied for private
inspection.

## References

Benhabib, J., Bisin, A., and Zhu, S. (2011). The distribution of wealth and
fiscal policy in economies with finitely lived agents. *Econometrica*, 79(1),
123–157. <https://doi.org/10.3982/ECTA8416>.

Benstead, C., Politi, M., Bergsman, D. S., and Pozzo, L. D. (2026). An automated sampling workflow for
parallel long-term membrane diffusion cell testing. *Digital Discovery*, 5, 1312–1324.
<https://doi.org/10.1039/D5DD00523J>.

Condon, J. J., and Ransom, S. M. (2016). *Essential Radio Astronomy*.
Princeton University Press. Chapter 2, radiation and absorption.
<https://www.cv.nrao.edu/~sransom/web/Ch2.html>.

Coupé, C., Oh, Y. M., Dediu, D., and Pellegrino, F. (2019). Different languages,
similar encoding efficiency: Comparable information rates across the human
communicative niche. *Science Advances*, 5, eaaw2594.
<https://doi.org/10.1126/sciadv.aaw2594>.

Cuesta, J. A., Delius, G. W., and Law, R. (2018). Sheldon spectrum and the
plankton paradox: two sides of the same coin—a trait-based plankton
size-spectrum model. *Journal of Mathematical Biology*, 76, 67–96.
<https://doi.org/10.1007/s00285-017-1132-7>.

Deal, E., Perron, J. T., Kusack, K., Benavides, S., Bradley, R., Zhang, Q., Kamrin, K.,
and Venditti, J. G. (2026). Generalizing sediment transport experiments from narrow
flumes to wider channels. *Journal of Geophysical Research: Earth Surface*, 131, e2025JF008712.
<https://doi.org/10.1029/2025JF008712>. Data: <https://doi.org/10.20383/103.01325>.

Fabbri, R. (2024). The Orthopolity cosmological principle and the Natural distribution law.
Author's essay, 14 August. <https://ttm.github.io/2024/08/14/power.html>.

Fabbri, R., and Oliveira Jr., O. N. (2017). *A simple model that explains why inequality
is ubiquitous*. Manuscript dated 17 March 2017, 13 pp. Publication status unverified.

Fixsen, D. J., Cheng, E. S., Gales, J. M., Mather, J. C., Shafer, R. A., and Wright,
E. L. (1996). The cosmic microwave background spectrum from the full COBE FIRAS data set.
*The Astrophysical Journal*, 473, 576–587. <https://doi.org/10.1086/178173>.
Source article: <https://arxiv.org/abs/astro-ph/9605054>.

Fontana, A., and Bellon, L. (2023). Linking fluctuation and dissipation in spatially
extended out-of-equilibrium systems. *Physical Review E*, 107, 034118.
<https://doi.org/10.1103/PhysRevE.107.034118>. Data:
<https://doi.org/10.5281/zenodo.7640708>.

Gangan, M. S., and Athale, C. A. (2017). Threshold effect of growth rate on
population variability of *Escherichia coli* cell lengths.
*Royal Society Open Science*, 4, 160417. <https://doi.org/10.1098/rsos.160417>.

Genthon, A. (2022). Analytical cell size distribution: lineage-population bias
and parameter inference. *Journal of the Royal Society Interface*, 19, 20220405.
<https://doi.org/10.1098/rsif.2022.0405>. Revised exposition:
<https://arxiv.org/abs/2206.06146v2>.

Klass, O. S., Biham, O., Levy, M., Malcai, O., and Solomon, S. (2006).
The Forbes 400 and the Pareto wealth distribution. *Economics Letters*,
90(2), 290–295. <https://doi.org/10.1016/j.econlet.2005.08.020>.

Levin, D. A., and Peres, Y. (2017). *Markov Chains and Mixing Times*, second edition,
with contributions by E. L. Wilmer. American Mathematical Society.
<https://pages.uoregon.edu/dlevin/MARKOV/mcmt2e.pdf>.

Malerba, M. E., Palacios, M. M., and Marshall, D. J. (2018). Do larger individuals cope with
resource fluctuations better? An artificial selection approach. *Proceedings of the Royal
Society B*, 285, 20181347. <https://doi.org/10.1098/rspb.2018.1347>. Data:
<https://doi.org/10.5061/dryad.4mh47r7>.

Nelson, D., et al. (2019a). The IllustrisTNG simulations: public data release.
*Computational Astrophysics and Cosmology*, 6, 2. <https://doi.org/10.1186/s40668-019-0028-x>.

Nelson, D., et al. (2019b). First results from the TNG50 simulation: galactic outflows
driven by supernovae and black hole feedback. *Monthly Notices of the Royal Astronomical
Society*, 490, 3234–3261. <https://doi.org/10.1093/mnras/stz2306>.

Odermatt, P. D., Miettinen, T. P., Lemière, J., Kang, J. H., Bostan, E.,
Manalis, S. R., Huang, K. C., and Chang, F. (2021). Variations of intracellular
density during the cell cycle arise from tip-growth regulation in fission yeast.
*eLife*, 10, e64901. <https://doi.org/10.7554/eLife.64901>.

Piantadosi, S. T., Tily, H., and Gibson, E. (2011). Word lengths are optimized for
efficient communication. *Proceedings of the National Academy of Sciences*,
108(9), 3526–3529. <https://doi.org/10.1073/pnas.1012551108>.

Pillepich, A., et al. (2019). First results from the TNG50 simulation: the evolution
of stellar and gaseous discs across cosmic time. *Monthly Notices of the Royal
Astronomical Society*, 490, 3196–3233. <https://doi.org/10.1093/mnras/stz2338>.

Planck, M. (1901). Ueber das Gesetz der Energieverteilung im Normalspectrum.
*Annalen der Physik*, 309, 553--563. <https://doi.org/10.1002/andp.19013090310>.

Tong, D. (n.d.). *Statistical Physics*. University of Cambridge Part II Mathematical
Tripos lecture notes, Sections 1.3, 2.2.1 and 3.2. Accessed 6 October 2026.
<https://davidtong.org/pdfs/teaching/statistical-physics/statphys.pdf>.

Wedler, C., Ferre, A., Azzan, H., Danaci, D., Petit, C., and Pini, R. (2024).
Binary adsorption equilibria of three CO2+CH4 mixtures on NIST reference zeolite Y
(RM 8850) at temperatures from 298 to 353 K and pressures up to 3 MPa.
*Journal of Chemical & Engineering Data*, 69, 4216--4229.
<https://doi.org/10.1021/acs.jced.4c00358>.

Wojcik, L. A. M., Pfennig, A., Flamm, S., Klauschies, T., Rosenbaum, B., Weithoff, G., and
Gaedke, U. (2025). Top-down control and species composition influence nonlinearly the
short-term response of experimental food webs to a nutrient pulse perturbation. *Proceedings
of the Royal Society B*, 292, 20251969. <https://doi.org/10.1098/rspb.2025.1969>. Data:
<https://doi.org/10.5061/dryad.51c59zwj5>.
