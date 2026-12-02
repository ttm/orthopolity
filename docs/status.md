# Project status and handoff

Last updated 2 December 2026. **Read this first in a new session.** It records what the authors
intend, what has been done and found, the current assessment, and the next steps, with pointers
to the files that hold the details.

**1 December — shorter standalone manuscript.** The [article](paper.md) is
about a third shorter than the previous draft. It introduces equal group
totals and individual inequality with 32 coins, then derives the linear and
logarithmic count predictions from one accounting equation. Each physical
example states when equal shares arise and what changes them. The 100 ms
worker calculation and the failed algal forecast carry the evidence section,
with brief summaries of other studies. The yeast section gives the 63.37%
prediction and the independent census test. The halo section explains why
large jumps stopped the forecast based on gradual growth. Extended
derivations and comparison statistics are in the supporting material. The
[11-page PDF](paper.pdf) is the current copy for author review.

The [baseline-only scoring command](cell-mass-shift.md#reproduce-or-score)
compares an independent census with the published forecast across all
logarithmic dry-mass bins. It gives each culture equal weight and reports the
distance for each culture and for their mean. The published 0.10 tolerance
applies to the mean comparison.

**30 November — second manuscript revision after author discussion.** The
[article](archive/2026-11-30/paper-readability-revision.pdf) opens with fifteen people whose groups hold equal totals
while individuals hold unequal amounts. The introduction explains why
reducing inequality can require sustained effort when the processes that
generate it keep operating. It ends with a roadmap. Section 2 derives the
count predictions with a numerical example and distinguishes the linear and
logarithmic measures. Section 3 shows how each mechanism produces equal
shares or a predicted departure. Section 4 opens with an observed comparison
and works the 78.8% processor forecast from a 100-millisecond budget.
Section 5 uses a 4 kg rod to show why equal chances of a cut position do
not produce equal mass per doubling. Section 6 works through the published
yeast forecast from birth measurements and gives the independent census test.
The 15-page PDF reviewed at 22:10 CET was recovered on 2 December from
local Git blob `7777bfd27dca66160b8a60c1d231a15bf860a8ca` and archived
at the link above. It matches both the
rebuild from the saved source and the archived page renders. The test
suite ran 849 Python tests with 43 skips and passed all 27 JavaScript tests.
All 46 registered runs and 1,168 file references verified. The independent
yeast census and the journal submission decision remain separate next steps.

**30 November — the yeast forecast is public before an independent census.**
The [dated forecast and scoring protocol](https://github.com/ttm/orthopolity/blob/339c7c8f908d6df2bd0156e25051c084c449640a/docs/cell-mass-shift.md)
and both pilot calculations are available at revision `339c7c8`. The first
data inquiry asks for all-age wild-type dry masses under the original growth
condition, including septated cells. Such a census could test the baseline
prediction even if measurements in a second condition are unavailable.
The lead author has sent the data inquiry and the
[manuscript](https://raw.githubusercontent.com/ttm/orthopolity/08b68c7679d8df5de37900e2bce9a835e76ff66e/docs/paper.pdf)
for coauthor review. The submission decision depends on coauthor feedback and
publication-cost coverage at *Journal of Physics: Complexity*. The baseline
experiment can proceed independently as soon as suitable measurements arrive.

The link sent for coauthor review pointed to the 28 November version. The
next manuscript revision cited Odermatt et al. (2021), gave the predicted
biomass share in a fixed dry-mass interval and identified the independent
census that can test it.

**29 November — first measured birth-mass forecast.** The [revised article](https://raw.githubusercontent.com/ttm/orthopolity/08b68c7679d8df5de37900e2bce9a835e76ff66e/docs/paper.pdf)
is public. A separate [fission-yeast experiment note](cell-mass-shift.md)
reports a calibration from 78 complete cycles in Odermatt et al. (2021).
Conditional on their birth masses representing a chronological lineage, the
model assigns 63.37% of biomass to cells of 32 to <64 pg. A twofold shift of
the entire birth distribution would move that share to 64 to <128 pg. In the
same trajectories, median dry mass in the last frame before separation was
50.28 pg compared with 49.73 pg from doubling median birth mass. The cumulative
distributions differed by 0.0308 doublings in Wasserstein distance. The
workbook has no culture or parent identifiers. These measurements check one
model premise and supply a forecast. Independent population shares remain
unmeasured in this study. The bacterial candidate excludes visibly constricting
cells from its snapshots. The next acquisition is culture-identified dry mass
at birth and in separate all-age snapshots under two balanced conditions.

**28 November — revised the claim and its empirical limits.** The [main article](paper.md)
now explains in Section 1 why a fixed total alone permits unequal shares and
what it would take to predict equal shares in nature. Classical equipartition
and a published model of plankton growth, division and predation illustrate
how established theories account for particular allocations. Section 2 compares
the inverse-cost prediction with the exponential probabilities obtained by
maximizing entropy at fixed mean cost. A test must specify the resource, measure,
range and observation period independently of the abundances, then predict a
second condition in which a competing explanation differs. The tolerance for
failure must be set before checking the outcome.

Section 6 proposes a prospective test in two balanced cell populations. If
the independently measured birth-mass distribution doubles in scale under the
Section 3.4 assumptions, the biomass shares per mass doubling should shift
by one interval. Persistence predicts the original shares. This test awaits
data. The 14-page article and 15-page journal review copy incorporate the
revision. The Python suite ran 839 tests with 43 skips, and all 46 registered
runs and 1,168 file references verified. The public article linked below is the
26 November version. Journal choice and author declarations remain pending.

**27 November — journal copies prepared for author review.** The provisional
venue is *Journal of Physics: Complexity*, as a Research Paper. The
[author brief](jphys-complexity-author-review.md) records the proposed keywords,
funding options, disclosure guidance and information that only the authors can
confirm. The local review package is in `output/pdf/jphys-author-review/`.
It includes a 12-point article, its editable sources, the supplement and a
draft cover letter. The editable files reproduce the 15-page article in a clean
directory. All 87 formerly local link regions in the 79-page supplement now
open pinned public destinations. Its 75 bookmarks, 21 figures and scientific
body text were checked against the published supplement. The public manuscript
is still available at the 26 November link below. Journal submission is
pending the authors' choice and declarations.

**26 November — revised article published and submission sources checked.**
The [13-page article](https://raw.githubusercontent.com/ttm/orthopolity/fc6cb30d3438e34e2a31ae938d8e5222511bcd4a/docs/paper.pdf)
downloads byte-for-byte as reviewed. The editable LaTeX and the two figure
files also reproduced that PDF in a clean directory. The [supporting material](https://raw.githubusercontent.com/ttm/orthopolity/fc6cb30d3438e34e2a31ae938d8e5222511bcd4a/docs/supporting-material.pdf)
accompanies this revision.

The [source notices](../data/NOTICE.md) identify the CC BY 4.0 Zenodo archive
matching all three Hatton biomass tables. Each GLOSSAQUA table now restores
from a verified January author commit. Its repository and the published
supplement carry different licence notices. For the ten plant CSVs, the
upstream files are identified and their redistribution terms remain
unspecified. For the submission, link readers to the GLOSSAQUA and plant
sources and their retrieval records. Frozen-input and run-registry checks passed.

The authors still need to choose the journal and confirm the byline,
affiliations, contributions, funding, interests and the scope of their review
of AI-assisted work. The first venue on the shortlist requires disclosure of
material AI assistance in the acknowledgements and a description in the methods
when it contributed to the research. [IOP author policy](https://publishingsupport.iopscience.iop.org/ethical-policy-journals/)

**26 November — full revision of the main article.** The [revised draft](paper.md)
opens with eight units per class, states orthopolity as a proposed natural law
and derives the distinct predictions for equal mass per gram and per doubling.
Section 4 tests whether three commission ranks selected in 2024 still received
similar totals in 2025 and reports predicted and observed job shares for both
computing workloads. After worker
replacement, the smallest matrices accounted for 79.0% of multiplications
against 78.8% predicted. The 0.78-percentage-point bound applies to changes in
CPU shares. The failed algal response appears in the abstract, a one-cut rod
gives an explicit counterexample, and Section 6 explains why the TNG results
stopped the local-drift forecast. The source links point to the public evidence
revision. The Python suite ran 839 tests with 43 skips, and the registry
verified 46 runs and 1,168 file references. The remaining submission work is
the journal choice, author declarations and outstanding data-use notices.

**26 November — manuscript and evidence-note release.** The version for journal
selection includes the TNG result in Section 6 and Figure S21 in the supplement.
The [article](https://raw.githubusercontent.com/ttm/orthopolity/a1130582d1468dca2034f47e0ecc3314cb50eb27/docs/paper.pdf)
and [supporting material](https://raw.githubusercontent.com/ttm/orthopolity/a1130582d1468dca2034f47e0ecc3314cb50eb27/docs/supporting-material.pdf)
are pinned to the reviewed PDF revision. The [TV evidence note](tv-distribution-evidence.md)
records the calculations behind the simulator comparison. Both PDF checksums
matched the reviewed builds, and 28 focused Python tests and 27 simulator tests passed.
The next author decision is the journal. The 23 November shortlist below records
the funding question and the remaining submission work.

**25 November — observed commissions published beside the TV simulator.**
The [Portuguese comparison](https://ttm.github.io/orthopolity/tv.html#dados-reais)
shows the three U.S. Managing Consultant ranks selected in 2024, their 2025
payments and a table of gross commissions for all 15 ranks on a common scale.
All 27 model tests passed. Browser checks covered keyboard access, the payout
controls and layouts at 320, 375 and 1280 pixels. The published HTML and CSS
matched the tested files after the [Pages deployment](https://github.com/ttm/orthopolity/actions/runs/45587455757)
of commit `004a632`. At that point the manuscript revisions were still local.

**23 November — real comparisons for the television example.** LifeVantage's
three U.S. Managing Consultant ranks received 33.93%, 32.13% and 33.94% of
their combined 2025 gross commissions. The ranks were selected from the 2024
report. Equal totals failed across the complete hierarchy. The [evidence note](tv-distribution-evidence.md)
also documents a contractual split across sponsorship levels, the existing
ocean biomass comparison by logarithmic body mass and Mexico's television
procurement. These are comparisons for the teaching example.

**23 November — journal shortlist for the authors.** The first recommendation
for the current interdisciplinary manuscript is *Journal of Physics: Complexity*
as a Research Paper. Its listed open-access fee is €2,505 before applicable VAT.
Check the corresponding author's institutional coverage when choosing the venue.
*The European Physical Journal B* is an alternative for a paper foregrounding the
physics of equalization. Its subscription route carries no article processing charge.
[IOP scope, article types and fees](https://publishingsupport.iopscience.iop.org/journals/journal-of-physics-complexity/about-journal-physics-complexity/) ·
[EPJ B scope](https://link.springer.com/journal/10051/aims-and-scope) ·
[EPJ B publishing options](https://link.springer.com/journal/10051/how-to-publish-with-us)

The venue decision belongs to the authors. For the submission draft, put the
worker-replacement prediction from Section 4.2 in the abstract, settle author
contributions and disclosures, and give readers a public, version-specific route
to the code and data. The [submission review](manuscript-evidence-review-2026-11-10.md#remaining-priorities-for-submission)
identifies the outstanding GLOSSAQUA, Hatton and plant-data notices.

**22 November — TNG result integrated into the article.** Section 6 reports
that in each adjacent interval about 1.3% of particles hosted at both endpoints
experienced a twofold or larger change in host mass. They accounted for 75%
and 85% of gross crossings on the primary logarithmic mass grid.
[Supporting S6.5](supporting-material.md#s65-where-mass-crosses-the-spectrum-in-tng50-4-dark)
and the [standalone cosmic report](cosmological-extension.md) explain how the
departure-bin estimate reversed the measured direction of flow in one bin.
Figure S21 compares the currents. The local-drift abundance forecast is closed
for these three outputs. A future test of the proposed log-orthopolic allocation
of collisionless total-matter mass requires independently specified transport
inputs and a prediction for absolute host counts in a separate population.

Both manuscripts were rebuilt and visually checked. The result appears on
page 12 of the [article](paper.pdf) and Figure S21 on page 74 of the
[supporting material](supporting-material.pdf). The six cosmic subsections
match their standalone counterparts, and the converter and terminology tests
pass. The next manuscript work is submission preparation, including the author
declarations, data notices and choice of venue recorded below.

**22 November — fixed-bin transport qualification completed.** The acquisition and inventory
milestone is on `origin/main` as `3b198e7`. Across the three fixed bin widths and all three
output pairs, every endpoint transfer matrix for TNG50-4-Dark accounts exactly for all
19,683,000 particles. The proposed **log-orthopolic collisionless total-matter allocation**
still lacks a qualified local-drift forecast. On the primary grid, allocating each displacement
to its departure bin gives normalized discrepancies of 0.809 and 0.873 in the adjacent
intervals (0 is agreement, 1 is maximal). Factor-two or larger changes account for 74.84%
and 85.09% of boundary crossings. Omitting the middle output hides 28.58% of gross crossings
among particles hosted at all three outputs.

**D3 decision for these data: stop the local-drift abundance forecast.** Reopening requires a
separately justified way to bound cadence, diffuse exchange and spatial assignment errors.
D4 independent-source transfer and D5 abundance validation remain conditional. The analysis
used three predeclared grids after the initial inventory diagnostics had been exposed. It
includes no validation target. All 839 Python and 27 JavaScript tests pass.
[Results and figure](cosmic-transport-development-results-2026-11-22.md) ·
[Development plan](cosmic-transport-development-plan-2026-11-22.md)

**21 November — TNG acquisition and inventory checks pass; cadence losses
measured:** the [development report](cosmic-development-results-2026-11-21.md)
retains the first material diagnostics for outputs **97/98/99**. All three
contain the same **19,683,000 unique particle IDs**, with exact host/diffuse
inventory closure and consistent global catalogue counters. The hosted fraction
rises from **50.9360% to 51.2885%**. All catalogue mass differences fit the stated
float32 final-rounding allowance. A separate audit verifies unit consistency
across all twelve snapshot chunks.

Among particles hosted at all three outputs, **33.43%** reverse their host-mass
change direction. Omitting the middle output loses **29.10%** of resolved
absolute log-mass variation and **32.30%** of resolved gross host/diffuse exchange.
These are measured coarsening losses; the finer cadence is not established as
converged. Being hosted at both endpoints does not imply a change of host
identity. The reading remains **log-orthopolic collisionless total-matter mass**;
the entire **TNG50-4-Dark run is development-only**, with no validation target.

The [fixed D2 plan](cosmic-development-acquisition-2026-11-20.md) acquired all
**27 files** within its unchanged 768 MiB cap: **505,904,305 cumulative response
bytes**, leaving **299,402,063**. The 57-byte initial API format error and the
first reader's incorrect per-file-counter assumption remain retained with their
sources and explicit corrections. No physical tolerance was loosened. Binary
schema, hashes, units and inventory pass. Raw files remain outside Git; keys
and signed download queries are absent from retained records. The
[authenticated metadata record](cosmic-metadata-qualification-2026-11-20.md)
keeps the separate D1 total at **19,587 / 1,048,576 bytes**.

**D2 is complete; D3 is partial.** Next fix development mass bins and measure
class stocks, transfer matrices, boundary currents and diffuse source terms;
compare direct endpoint current with the drift approximation and quantify
stationarity/nonlocal/cadence residuals. D4 remains conditional and D5 is not
ready. No abundance forecast, natural-law confirmation or empirical registry
entry is produced. All **819 Python tests**, **27 JavaScript tests** and the
**46-run / 1,168-reference registry** pass. Independent review checked the
material accounting and interpretation. Manuscripts, PDFs and prior frozen
studies/results remain unchanged; the historical `make all` baseline is retained.

The [alternative-source handoff](cosmic-source-pivot-2026-11-19.md) preserves
the 16 November pivot requested while TNG registration was pending. CAMELS
listing/snapshot access worked anonymously, but selected group files returned
403; it was not a fully qualified replacement. Abacus requires its own sampled
material observation model. Both remain fallbacks; unrelated closed searches
stay closed.

**12 November — readiness pushed; TNG access gate executed:** readiness commit
**ad9bd13** is on `origin/main`. The subsequent
[D1 access record](cosmic-metadata-access-2026-11-12.md) retains two anonymous
requests for `TNG50-4-Dark` run metadata. The first failed local Python certificate
verification before receiving HTTP; the second used the system CA bundle with
certificate/hostname verification enabled and received **HTTP 403**:
“Failed session auth (and no API-Key sent).” Total response content is **55 bytes**
within the shared **1 MiB** cap. Raw bytes, receipts, hashes and acquisition-code
snapshots are retained. This establishes the authentication requirement, not
successful metadata access. The author reports **no existing TNG access**.

D1 now **awaits authorized access**; its exact metadata manifest remains
incomplete. D2–D5 retain their dependencies. No account was created, no further
anonymous request is planned, and no particle, halo-mass or target array was
requested. The candidate remains **log-orthopolic collisionless total-matter
allocation** in DMO simulations. Resume metadata acquisition only after access
is available, with **1,048,521 response bytes** remaining in the shared budget.
Ten new offline probe/evidence tests pass; the probe handles capped and partial
responses, distinguishes HTTP from transport failure, and preserves receipts.
Terminology, whitespace and **196 local links / 2 anchors** also pass.
The earlier full-suite baseline remains below; manuscripts and prior frozen
studies/results/registry are unchanged.

**12 November — cosmic-test readiness completed:** the author-requested
[task ledger](cosmic-test-roadmap-2026-11-11.md) now contains a mechanism review,
bounded three-archive audit, operational input/target design and
[readiness decision](cosmic-test-readiness-2026-11-11.md). Proceed with bounded
material-transport development; a confirmatory cosmic abundance test is not yet
qualified. The candidate is **log-orthopolic collisionless total-matter mass in
dark-matter-only simulations**, among disjoint FoF hosts. Those particles
represent the cosmic total-matter inventory, not cold-dark-matter mass alone.

The conditional constant-current/constant-drift result passes mathematical
review, with quantitative departure bounds. Self-similarity and main-branch
growth alone do not imply it: incoming merger material can make long jumps.
TNG documents particle identities, memberships and a useful output sequence;
Quijote documents member-ID catalogues and independent standard realizations.
Actual membership closure, time/locality resolution, source terms, stationarity
and independently transferred prediction inputs remain unqualified. The inspected
CosmoSim MDR1 genealogy-only route is closed for lack of complete material-flow
inputs. No cosmic catalogue arrays, abundance fits or target outcomes were read.

The [measurement design](cosmic-test-design-2026-11-11.md) distinguishes exact
endpoint accounting from physical transport, predicts absolute counts and mass
stocks, excludes target-endpoint information from calibration, and requires
mass-compatible rivals. It remains a development design with unresolved
numerical validation thresholds. No actual validation target has been assigned
or sealed. The next step at this decision was a metadata-only `TNG50-4-Dark`
manifest through authorized access, capped at 1 MiB, followed by a bounded
development acquisition and eligibility measurements. The readiness report's **D1–D5** queue records the
dependencies and stop rules. At that point archive access was unverified;
the subsequent access-gate result is recorded above.

Validation: **711 Python tests**, **27 JavaScript tests**, the new manufactured
transport checker and **46 registry runs / 1,168 references** pass under the
existing Python 3.11 environment. `make cosmic-transport-design` is now part of
`make all`; its largest stationary-cascade error is below **6.2e-11**. Independent
review checked equations, source claims, measurement identity and target roles.
The manufactured examples are not empirical evidence. Full analysis regeneration
was not repeated; the 10 November `make all` baseline is retained. Manuscript
sources/PDFs, frozen protocols, inputs, forecasts, results and registry are
unchanged. All **303 local links / 2 anchors** in changed/new Markdown pass,
as do terminology and whitespace checks including untracked deliverables.

**11 November — natural-law revision and cosmic conjecture completed:** the
[author-approved roadmap](manuscript-roadmap-2026-11-10.md) is implemented.
The main article explicitly proposes orthopolity as a natural law and begins
with a reproducible finite log-orthopolic illustration: counts `(8,4,2,1)` times
costs `(1,2,4,8)` give resource `(8,8,8,8)`, total 32. The picture leads to the
allocation equation, normalized densities and the log/linear distinction before
accounting proofs and inverse inference. The orthopolic umbrella separates
accounting, mechanisms, constrained predictions and exploratory interpretations;
Gaussian aggregation remains complementary.

The new [cosmic report](cosmological-extension.md), mirrored in supporting S6,
develops a finite-domain log-orthopolic cosmological conjecture. It distinguishes
stellar inventory from galaxy richness, reviews published stellar/galaxy and
simulated subhalo signs and departures, and derives a conditional mass-flow
profile with a further normalization/count prediction. It neither identifies a
universal cosmological constant nor reports a newly executed empirical test.
The [revision review](manuscript-revision-review-2026-11-11.md) maps new claims and
checks. README, glossary, reference catalogue and historical scope notes agree.

Validation: **8 manuscript/terminology tests**, **46 registry runs / 1,168
references**, and local link/anchor checks pass. Supporting **S1--S5 are
byte-for-byte unchanged**, as are frozen inputs, forecasts and results. The
new PNG/SVG illustration is deterministic under the existing Python 3.11
environment. Both final PDFs (**13 main / 77 supporting pages**) are visually
reviewed, warning-free and byte-identical across two forced builds. The full
`make all` was not rerun for this editorial/theoretical revision; its successful
10 November baseline is retained below. Work remains on `main`. Source revision
**19a15a2** is committed; the delivery PDFs use its fixed timestamp and repeat
byte-identically. All 90 pages match the reviewed versions in text and pixels.

The next scientific step for cosmic validation is to qualify a public source
with independently calibrated assembly/transport inputs and a separate abundance
target, then specify a test before inspecting that target. The published examples
in S6 are already exposed and remain exploratory. Earlier source-qualification
stops and the existing-public-data-only constraint remain in force; declarations,
permissions and venue preparation remain separate submission work.

**10 November — full replay repaired and evidence reviewed:** `make all` now
passes in the existing Python 3.11 environment, including **711 Python tests**,
**27 JavaScript tests** and every analysis stage in that target. Registry
verification remains **46 runs / 1,168 references**. The BioMe diagnostic
differs from its retained JSON only by floating values, at most **2.27e-13**;
its original independent verifier still passes. A separate replay checker uses
that verifier's existing numerical tolerances while keeping design metadata,
types, counts and provenance exact. Inventory and PNG still require byte
identity. This is a retrospective replay-policy amendment, not a claim that
the regenerated JSON is byte-identical or a change to an empirical threshold.
Nine new regression tests and independent code review check the comparison.
All historical regenerated result noise was audited and restored; frozen
analysis/protocol/input/result bytes and registry entries are unchanged.
The [reproduction record](reproduction-2026-11-10.md) retains the distinction,
commands, differences and hashes.

The [main/supplement evidence review](manuscript-evidence-review-2026-11-10.md)
maps the principal claims to their measures, derivations, empirical comparisons
and limits. It corrected a mislabeled linear-cost runtime comparator, narrowed
the Dunaliella ranking and raw-OD statements, and updated the later-study
synthesis and registry guide. Three detached figure captions were repaired in
the supporting source. The general-law title and ambition remain unchanged;
no new observations or empirical confirmations are claimed. The rebuilt
**12-page article and 74-page supplement** are visually checked, warning-free
and byte-identical across two forced final builds from manuscript-source commit
**632f869**, as recorded with the replay. All 86 pages render identically to the
reviewed working-tree PDFs after fixing their build timestamps to that commit.

The [storage-intervention readiness decision](storage-intervention-readiness-2026-11-10.md)
now supplies the input/target manifest, divergent forecasts, uncertainty and
qualification gates, and exact conditions for reopening a source. Its physical
storage weights are **neither log-orthopolic nor linear-orthopolic size allocation**.
No retained public archive qualifies the closed storage-change intervention and
separate coupling control; the empirical test remains unrun. A full-storage
forecast also coincides with established hydrostatics, so success would establish
a scoped transfer, not unique support over that theory. Next qualify a specifically
identified new independent-input deposition if one appears; otherwise advance
author declarations, source permissions/attribution and venue preparation from
the completed evidence review. The existing-public-data-only constraint and
closed bounded source searches remain in force.

**5 November — guided interface and explicit scope:** the
[public laboratory](../site/index.html) now begins with three guided scenarios,
a concrete three-class example and a three-step interaction: choose an input,
execute a rule, inspect the change. The default has 30 objects per class and
representative costs **(2, 8, 32)**, giving budget **1,260**. The **log-orthopolic**
target has resource **(420, 420, 420)** and equivalent counts
**(210, 52.5, 13.125)**. Changing only to **linear-orthopolic** weights makes this
particular initial state already neutral; a third guide separates a random
realization from its exact ensemble expectation.

The default resource chart shows **100 R_i/R_i***, so 100% means that class's
own quota, not the entire budget. Raw class stocks and reference-normalized
resource remain selectable. A per-class numeric editor complements bulk input;
an inspection table distinguishes object quantities, resource shares and object
shares. A one-step control, explicit initial/evolution/analytic-preview states,
and visible pending/invalid-edit notices clarify what the graphs represent.
Technical controls and formulas use expandable sections. Essential text is
larger; tables include mobile scrolling guidance, and playback suppresses
continuous screen-reader announcements. Shared links preserve the view and
selected class while remaining compatible with previous laboratory and TV links.

An explicit **purpose, capabilities, coverage and limits** section distinguishes
the four simulations, the separate TV interface, and documented assembly,
storage, radial transport and thermal-mode models. It records the finite grid,
power-law representative costs, closed single-resource budget, fractional
counts, model-time conventions, unsupported constraints and lack of empirical
inference. FAQs and a short glossary explain common misreadings. The
[Portuguese catalogue](orthopolity-processes.md) and README carry the same guide.
This changes presentation and interaction, not the four mathematical engines,
the research claims, manuscripts or empirical registry.

Validation: all **27 JavaScript model tests**, browser-script syntax and the
Python terminology test pass. Browser checks cover all four mechanisms under
all three measures; exact guided-example budgets; quota/raw/density views;
quick and bulk edits, including invalid and 24-class extreme cases; inspector
and view restoration in shared links; analytic preview, stepping, playback,
CSV export and previous laboratory/TV URLs. Desktop and 320px/390px layouts
were checked without page overflow; the browser console reports no warnings
or errors. The full Python suite and `make all` were not rerun for this UI-only
revision; the existing BioMe byte-comparison limitation is unchanged.
Publication of **d8ce33b** succeeded in
[Actions run 42006677664](https://github.com/ttm/orthopolity/actions/runs/42006677664).
The live page at **https://ttm.github.io/orthopolity/** was opened and its
three-class input, linear-measure guide, stochastic mean markers and analytic
preview verified; no browser warnings or errors were reported.

**4 November — interactive process laboratory:** the new
[Portuguese process catalogue](orthopolity-processes.md) distinguishes the common
allocation relation from its mechanisms and accounting constructions. The
[public home page](../site/index.html) now accepts arbitrary admissible nonnegative
vectors over 2–24 geometric size classes, declares representative costs q=k^d,
and compares **log-orthopolic**, **linear-orthopolic** and predefined-class
reference weights. All four implemented dynamics conserve total resource;
equivalent object counts may change and be fractional.

Global exponential relaxation, connected neighbor diffusion and randomly
scheduled proportional pair balancing converge to the declared allocation.
Beta-distributed pair division instead converges in ensemble mean and invariant
law; individual snapshots remain noisy. The interface shows the exact ensemble
expectation separately, identifies its direct analytic-target view, and includes
animation, editable initial counts, deterministic seeds, reference-normalized
resource charts, abundance charts, class tables, CSV export and shareable links.
The [TV interface](../site/tv.html) is retained; previous root URLs carrying its
scenario parameters redirect to that page. The catalogue also covers whole-object
assembly, fixed-group receipts, storage equalization, radial transport and thermal
equipartition with their distinct reference measures and limits.

Validation: **17 new model tests**, **10 existing TV model tests** and all
**702 Python tests** pass in the existing Python 3.11 environment. Independent
analytic checks include two-reservoir diffusion, short-time local flux,
exponential distance decay, inverse-cost targets, conservation, seeded paths,
and stochastic means/variance. Registry verification remains **46 runs / 1,168
references**. Browser checks cover all four dynamics under three measures,
custom and invalid inputs, analytic targets, shared-link reload/fallback,
CSV export, playback, and responsive 320px/390px/desktop layouts.
`make test` and the Pages workflow now include both JavaScript models.
Full `make all` was not rerun for this standalone interface; the previously
recorded BioMe byte-comparison limitation remains unresolved. Historical
analyses, manuscripts and empirical registry entries were not changed.

This is constructed exploration, not new empirical confirmation or a claim that
every process increases individual inequality. The next scientific step remains
a separately specified resource/constraint intervention and an independent
prediction. Publication of **0e0ab5a** succeeded in
[Actions run 41921224635](https://github.com/ttm/orthopolity/actions/runs/41921224635)
at **https://ttm.github.io/orthopolity/**. The deployed laboratory was opened,
its diffusion/ensemble/analytic-target calculations checked, and the retained
TV page verified. No browser console errors or warnings were reported.

**4 November — interactive TV allocation example:** the
[Portuguese model](tv-distribution-model.md) and dependency-free
[web interface](../site/tv.html) illustrate equal direct gifts alongside
unequal supply-chain receipts. The default has 100 million citizens, a R$2,000
TV each, and 10% of the R$200 billion procurement budget allocated once to
selected commissions/profits. Five disjoint geometric groups receive R$4 billion
each: 10,000 sellers share one pool, while the single factory owner receives
another. Remaining production costs are separate; successive gross sales are
never counted repeatedly as profit.

Equal level pools give **discrete orthopolity by predefined level**, and a
finite **log-orthopolic grid in positive additional receipts**, not
linear-orthopolic allocation or orthopolity in TV-plus-money benefits.
The default additional-receipt Gini is **0.999972842**; the gross-benefit
Gini is **0.090906622**. The interface compares equal-level pools, top-weighted
pools and a universal dividend, with optional uniform financing, Lorenz curves,
full tables, CSV export and shareable scenarios. All-zero balances are identified
as having undefined Gini/Lorenz measures in the interface.

This is a constructed teaching example, not empirical confirmation or a forecast
of national wealth inequality. Costs' recipients, initial wealth, subjective
utility and complete fiscal incidence are outside the individual account.
No empirical registry entries, manuscript revisions or regenerated historical
results were added. Next use it to explain the distinction between equal objects,
equal resource per class and equal individual receipts; any empirical use needs
independently fixed inputs and a separate prediction.

The [GitHub Pages workflow](../.github/workflows/pages.yml) tests and publishes
only `site/` to **https://ttm.github.io/orthopolity/** from `main`.
Publication of **fe66c7b** succeeded in
[Actions run 41851376791](https://github.com/ttm/orthopolity/actions/runs/41851376791);
the public page was opened and its live calculations verified without console errors.
Validation: **10 Node model tests and all 702 Python tests pass** using the
existing Python 3.11 environment; registry verification remains **46 runs /
1,168 references**. Browser checks cover all allocation rules, financing, zero
receipts, invalid inputs, shared-link reload/fallback, CSV export, and desktop /
390px mobile layout without page overflow or console errors. `make test` now
includes `make tv-model-test` and needs Node.js 18+; no npm packages are required.
The first attempt with global Python lacked pandas/pyproj/shapely; rerunning in
`build/main-venv-2026-10-09` resolved it. Full `make all` was not rerun for this
standalone interface; the previously recorded BioMe byte-comparison limitation
remains unresolved.

**1 November — whole-object assembly derived and verified:** the
[new model](whole-object-assembly-2026-10-31.md), started 31 October, replaces
continuous equivalent counts with integer monomers, dimers and tetramers.
Both assembly and breakup conserve the full material budget. Constant feasible
channel rates give asymptotic equal expected mass across fixed logarithmic mass
classes, with an exact finite-budget correction; mass-action kinetics give a
different allocation despite the same budget and reactions. This is a constructed
mechanism study using established stationary-distribution theory, not empirical
evidence or a new general theorem. Reference measure: **log-orthopolic in
physical object mass**, with three predetermined bins of width ln(2).

At budget 24, analytic baseline shares are **(0.345238, 0.345238, 0.309524)**
for constant channels and **(0.055882, 0.182557, 0.761562)** for mass action.
Doubling tetramer association predicts distinct reallocations; multiplying all
rates by three changes only the clock. High-budget channel snapshots converge
to a broad Dirichlet(1,1,1) law, with share variance **1/18**, even though the
mean shares approach thirds. No concentration of individual snapshots is claimed.

The [configuration](../configs/whole_object_2026-10-31.json), implementation
and [forecasts](../results/whole-object-assembly-2026-10-31/predictions.json)
were pushed in **895e774** before the five specified simulation scenarios.
All **20,480 trajectories / 894,172 jumps** conserve integer mass. Maximum
mean-share error is **0.003802**, below the frozen simultaneous bound **0.035474**;
time-five comparisons use transient forecasts rather than presumed equilibrium.
Stationary linear solves agree within **1.67e-15**; an independently coded
scalar-rate audit checks 18,547 quantities within **1.21e-13**. The
[verification artifact](../results/whole-object-assembly-2026-10-31/verification.json)
retains every scenario. Mathematical verification is not empirical confirmation.

Main 3.1 and new **supporting S3.10** state the mechanism, kinetic boundary and
snapshot qualification; a three-panel analytic figure shows all three.
`make whole-object-assembly` replays forecasts, audit, simulations and both
figure formats byte-for-byte, and is included in `make all`. All **702 tests**
and registry verification pass; registry remains **46 runs / 1,168 references**.
Full `make all` was not rerun: the older BioMe byte-comparison limitation remains
unresolved. General-law title/ambition and existing-public-data-only constraint
persist. A future empirical test needs independently measured assembly/breakup
rates, complete material accounting and a separate intervention; another fitted
abundance curve does not supply that test.
The **12-page main article and 72-page supplement** are visually checked,
warning-free and byte-identical across two forced builds from **d0b9cdf**;
the [verification record](reproduction-2026-11-01.md) retains the complete checks
and PDF hashes.

**30 October — normal aggregation and natural allocation distinguished:** the
author's argument now appears concisely in main section 5, with the derivation
and examples in **supporting S3.9** and definitions in the [glossary](glossary.md).
Normality is a bell-shaped Gaussian form; additive aggregation gives it under
central-limit conditions. The **natural (orthopolic) distribution** names the
normalized neutral inverse-resource profile for independently fixed objects,
resource requirements, domain and reference measure. Homogeneous geometric
requirements give power-law densities with exponent **d+1 for log-orthopolic**
and **d for linear-orthopolic** allocation, both expressed relative to linear
size. The naming does not establish the prevalence of either family in nature.

The same ideal inverse-square candle flux gives intensity densities proportional
to **I^(-3/2)** under uniform-radius sampling and **I^(-5/2)** under uniform-volume
sampling. These sampled flux histograms are not object-allocation evidence.
Nested boxes retain exact complete-level accounting; mixed household inventories
remain an empirical question. Canonical harmonic modes show coexistence:
Gaussian coordinates and equal mean energy under mode counting, neither
log-orthopolic nor linear-orthopolic size allocation. The uniform-cut
fragmentation boundary in S3.8 remains explicit.

No empirical data, forecasts or registry entries were added. Six analytic
change-of-variable checks agree in normalization and mean within **8.88e-16**;
independent scientific review found no remaining blocker after precision edits.
All **692 tests** and registry verification pass, with **46 runs / 1,168
references**. Full `make all` was not rerun; the previously documented BioMe
byte-comparison limitation remains unresolved. The title and general-law
ambition are unchanged. Next develop independent allocation mechanisms or
predictions within the existing-public-data constraint; terminology alone
does not strengthen empirical evidence or justify another broad dataset search.
The **12-page main article and 70-page supplement** are visually checked,
warning-free and byte-identical across two forced builds from **91476d3**;
the [verification record](reproduction-2026-10-30.md) retains the checks and hashes.

**29 October — fragmentation search closed; an analytic boundary added:**
the [three-archive audit](fragmentation-source-audit-2026-10-28.md) reaches its
agreed stopping rule. Lin's workbook lacks full fragment distributions; Rae's
spectra have a geometry-density budget without qualified measurement uncertainty
and an unresolved percentage denominator; the deep-sea chip archive lacks an
independently measured removed-mass budget. Four public workbooks are retained,
but no numerical experimental worksheet outcomes were decoded and no empirical
run was added. Published aggregate results were exposed. A weaker conditional
study was not substituted after the original qualification failed.

Main 5 and **supporting S3.8** now state a precise analytic limit: uniform
spatial cuts conserve mass in every realization and give fragment labels equal
expected mass, but do not give size classes equal expected mass. For eight
fragments, three equal logarithmic mass intervals have expected window-mass
shares **20.3071%, 41.9662%, 37.7267%**, rather than thirds. These are ratios of
expected masses, not means of per-run normalized shares. The reference measure
is **log-orthopolic in fragment mass**; the separate missing-mass completion
bound is log-orthopolic in sieve diameter. The ideal mechanism is specified
before outcomes and credited to established random-spacing theory. It supplies
an applicability boundary, not new empirical evidence or a contradiction of
the conditional class-exchange model. Title and general-law ambition remain.

The [analytic record](../results/fragmentation-boundary-2026-10-28/analytic.json)
checks exact rational arithmetic, 12 quadrature cases, 4,096 generated
mass-conserving partitions and 60 independent linear programs for each of two
missing-mass formulas. Maximum normalized quadrature error is **1.11e-16**;
missing-mass and TV formulas agree with LPs within **5.68e-14** and **1.11e-16**.
The source audit verifies 13 retained files, four provider checksums and five
sheet schemas. Both checks are included in `make all`; **692 tests**, registry
verification and byte-identical analytic replay pass. Full `make all` was not
rerun: the previously documented BioMe numerical byte-comparison limitation
remains unresolved. Registry remains **46 runs / 1,168 references**. The
**12-page article and 69-page supplement** are visually checked, warning-free
and byte-identical across two forced builds from **dcb4ca3**; the
[verification record](reproduction-2026-10-29.md) preserves the commands and hashes.
Next consolidate the article's conditional
mechanisms, transferred empirical predictions and known boundaries; do not
default to another open-ended dataset search or reopen these candidates without
new independent measurement information.

**28 October — allocation prediction specified; public-source round closed:**
the [new specification](allocation-prediction-specification-2026-10-28.md)
predicts a complete class allocation from independently fixed requirements,
reference weights and constraints, without requiring a power-law spectrum.
An independently measured resource budget and absolute cost scale additionally
predict absolute amounts. Calibration identifiability uses within-condition
contrasts; the specification fixes the meaning of failure and requires
dataset-specific uncertainty, power and acceptance thresholds before targets.
This is a design, not a registered empirical test or new evidence.

The [physics audit](physics-allocation-source-audit-2026-10-28.md) verifies four
public optical workbooks and ten sheet schemas. They contain final mode
allocations, theory and simulations, but do not supply the measured initial
inputs needed for the proposed independent forecast. Active-mode coverage and
shared image-calibration uncertainty also need qualification. A related optical
paper supplies simulations and request-only data. The
[chemistry audit](chemistry-allocation-source-audit-2026-10-27.md) examines three
families; none establishes both independent resource inputs and target allocation
observations. No new numerical target arrays were decoded or authors contacted.
Published summaries and fitted parameters were exposed. Mode/species/volume
weights are neither log-orthopolic nor linear-orthopolic size allocation.

The source audit caught and repaired a provisional XLSX sheet-order mapping
error by following relationship IDs. URLs, hashes and corrected schemas are
retained; originals stay in ignored `build/` because redistribution terms are
unverified. The mathematical specification received independent review.
Registry remains **46 runs / 1,168 references**; article, PDFs and prior results
are unchanged. **692 tests**, registry verification, the four-workbook schema
replay and local documentation links pass. Full `make all` was not rerun for
this design/source-audit change; its previously recorded BioMe byte-comparison
limitation remains unresolved. Stop this bounded search round: further progress
requires a specific public deposition with independent initial inputs and a separate final
allocation, not another fit to these exposed curves. The title and ambition to
establish the general law are retained; this round improves testability, not
the empirical strength of the claim.

**26 October — public thermal transfer completed, accuracy scenario fails:** the
[wall result](hotbox-transfer-results-2026-10-26.md) predicts **210 interior
means** from one lower-forcing calibration and separate target anchors.
Mean absolute error is **1.7473°C**, versus geometric **2.1873°C**, fixed-additive
**1.9096°C**, and persistence **4.1412°C**. Predictive improvement does not supply
adequate absolute accuracy: **83/210** targets, including **61/174** whose
profiles pass the frozen range/drift checks, exceed the conditional transfer
envelopes. The full-cohort verdict is **qualification incomplete**. In the only
fully gate-qualified target experiment, three of 42 means still exceed bounds.
All failed/unqualified observations remain in the scores. Published convection
findings were exposed; the result does not identify convection uniquely or
measure conserved heat throughput. The reference coordinate is physical depth/
thermal resistance, neither log-orthopolic nor linear-orthopolic size allocation.

Original design **69deda5** stopped at missing calibration/control sensor 8_f.
A [dated availability amendment](hotbox-transfer-amendment-2026-10-26.md) excluded
its whole position before targets; **a18fbec** also repaired numerical verifier
roundoff without changing predictions. Forecast **0db6966** was pushed before
all 38,010 target cells. Independent forecast calculations check 2,975 quantities;
separate parsing verifies **88,690 temperatures and 1,267 clocks**, and 4,934
result comparisons agree within **1.43e−14**. Registry **46 / 1,168** preserves
all earlier entries. Supporting S5.21 retains the full qualified result; the
main article's claims remain unchanged. **692 tests pass**; the new thermal and
preceding circuit studies replay byte-for-byte. Full `make all` stops at the
older BioMe exact-byte comparison: maximum numerical difference **2.27e−13**,
no nonnumeric changes, and its independent verifier still passes. Historical
regeneration noise is restored rather than committed. The **67-page supplement**
is visually checked, warning-free and byte-identical across two forced builds
from source **942f5b6**; the **12-page main PDF is unchanged**. See the
[validation record](reproduction-2026-10-26.md) for this environment limitation.

**Author constraint:** further empirical work uses **existing public data only**.
The closed storage experiment remains unrun. Next prioritize an independently
specified resource/constraint intervention that adds allocation discrimination;
do not refit these now-exposed wall targets as confirmation or treat another
transport response alone as unique general-law evidence. The four dynamic wall
files remain numerically unopened.

**25 October — next allocation intervention sharpened:** the
[storage design](storage-intervention-design-2026-10-25.md) separates changing
capacity from changing coupling. Coupling alone preserves the endpoint when
the network stays connected; independent nonlinear storage curves predict a
different allocation after a capacity change. A constructed example matches
both baseline stocks and local kinetics, yet doubling the first store gives
**(1.44424, 0.72212, 0.83364)** instead of the linear forecast
**(1.5, 0.75, 0.75)**. This is an analytic qualification, not new empirical
evidence or a new network-thermodynamics claim. Reference weights are volumes
at a fixed reference height, neither log-orthopolic nor linear-orthopolic size
allocation. Eight fixed cases agree between state-coordinate ODE calculations
within **1.21e−10**; conservation, energy, endpoint, clock-rescaling and
susceptibility checks pass. Main 3.1 points to new supporting S3.7.
All **680 tests** and the complete `make all` replay pass, including the new
source/schema audit and analytic intervention checks. Known regeneration noise
is excluded from the changes.
The **12-page main article and 66-page supplement** are visually checked,
warning-free and byte-identical across two forced builds from source commit
**c5c7c09**. The title and general-law ambition are unchanged.
The [bounded source audit](storage-source-audit-2026-10-25.md) obtains two
additional public archives: a 144-node circuit intervention and eleven full-scale
wall experiments with explicit sensor maps. All source hashes and inventories
replay; no numerical experimental values were converted or reported. Neither
archive supplies the closed capacity-versus-coupling cohort. The dummy RC
controls vary external instrument load, not measured storage. Registry remains
**45 / 1,149**. Next require complete independently measured storage curves,
whole-budget stocks and qualified endpoint uncertainty; a baseline capacity
and a fitted decay rate cannot establish the finite intervention forecast.

**25 October — independent circuit forecast and mechanism boundary:** the
[result](rlc-boundary-results-2026-10-25.md) predicts **78/78 separated signs**
among 80 previously unexposed impedance observations. The observed crossing
bracket **1496.43–1584.49 Hz** overlaps the conditional component envelope
**1406.85–1577.08 Hz**; the nominal crossing itself misses. Fixed RLC curve
error is **12.17%**, below the **39.44% lower bound for every collocated passive
RC network**. Magnetic storage requires an additional state while preserving
energy accounting. This is one driven circuit with known publication fits,
one previously exposed row excluded, no instrument-error model and no unique
general-law confirmation. Reference weights are physical capacitances, neither
log-orthopolic nor linear-orthopolic size allocation.
Design **62d1313** and forecasts **e9e7845** were pushed before the 80 responses.
Eleven synthetic tests and **254 independent calculation checks** pass, maximum
difference **2.27e−13**. Separate JSON/MAT decoding exactly matches **486 numeric,
81 complex and 243 released values**. All circuit artifacts replay byte-for-byte.
Registry **45 / 1,149**, with the earlier 44 entries byte-preserved. All **680
tests** and `make all` pass, including complete circuit replay. Main 3.1 and
supporting S5.20 retain the result. The main text stays **12 pages** by condensing
details retained in the supplement, now **65 pages**. Both PDFs are visually
checked, warning-free and byte-reproducible from committed sources. The
[thermal audit](physics-source-followup-2026-10-24.md)
retains accessible data but stops at missing sensor maps/boundary inputs without
numerical temperature access. Next seek a separate component/topology intervention
with independent storage and instrument uncertainty; do not refit these responses
as confirmation.

**23–24 October — BioMe raw-stock diagnostic complete:** a
[new accessible archive](biome-stock-audit-results-2026-10-23.md) supplies 30
pairs, separate standards and no-pore controls. Both deposited scripts assign
the wrong optical channel/calibration to bromocresol-purple mass; the independent
implementation uses the documented dye-specific measurement. No-pore controls
show **8.22–32.30% apparent stock loss**, so porous-pair deficits cannot identify
connector capacity. Control normalization can turn a declining stock estimate
into a ratio as high as **139.73%**. This diagnoses measurement assumptions;
it is not a failure of complete-system conservation or a new network test.
Design `43b1bd2` and reviewed amendment `59bd2b7` were pushed before numerical
access. Seven synthetic tests pass; independent decoding matches **18,840**
optical cells and **628** time cells, with **26,799** calculation comparisons
agreeing within **4.55e-13**. The diagnostic and figure replay byte-for-byte.
All **669 tests**, full analysis regeneration and the new audit replay pass.
Registry **44 / 1,128** remains unchanged; physical
chamber volume is the measure, neither log-orthopolic nor linear-orthopolic
size allocation. The [fresh source follow-up](network-source-followup-2026-10-23.md)
records other leads; none supplies the missing independently characterized
network cohort. Supporting S5.19 now explicitly credits Lizana and Konkoli's
established reservoir/tube diffusion theory. Its **64-page PDF** is visually
checked, warning-free and byte-reproducible; the **12-page main PDF** is unchanged.
Next require separate storage and
observation qualification; do not refit these exposed dye curves as confirmation.

**23 October — topology prediction qualified more sharply:** the
[public-source audit](topology-source-audit-2026-10-23.md) retains eleven new
methods/metadata files. Accessible archives still lack a qualifying closed
pair-to-network comparison: some fit conductances to the target response,
others measure driven flow, terminal discharge or changing geometry. No new
numerical response arrays were decoded and no empirical study was added.
The [analytic link-storage counterexample](topology-storage-2026-10-23.md)
shows identical pair curves, conserved observed totals and identical network
endpoints with different network slow times: **5.23607 versus 8.29086** relative
to the pair, a **58.34% increase**. The complete conservative model remains
valid; omitting connector capacity causes the failed reduced forecast. A
separate pair common-mode preparation identifies that capacity before network
access. The reference measure is physical capacity, neither log-orthopolic nor
linear-orthopolic size allocation. Seven fixed analytic cases agree with
independent stiff edge-flux integration within **2.05e-12**. `make all` now
includes the analytic topology checks; **662 tests** pass and the registry
remains **44 runs / 1,128 references**. Main 3.1 points to new supporting S5.19;
the PDFs are **12/64 pages**, visually checked without typesetting warnings and
reproduced byte-for-byte from the committed sources.
Next require independently bounded connector storage as well as matched kinetics
and stock observations. Do not reopen already excluded archives without new
information or count this model qualification as empirical confirmation.

**22 October — membrane-pair transfer complete:** the
[result](membrane-exchange-results-2026-10-22.md) predicts all 56 later chamber
observations from four earlier pairs and eight target baselines, with no target
rate fit. Primary contrast MAE is **0.042285 of initial total**, versus
**0.547178** for persistence, **0.462221** for instant mixing and **0.041383**
for empirical interpolation. Gains over the limiting models are **92.27% and
90.85%**; the empirical alternative is better by 2.18%, so all-benchmark
superiority fails. The separate target stock test gives **p=0.30855**;
observed recovery is **94.82–106.51%** of sampling-adjusted initial stock.
This is conditional diffusion transfer using compartment volume, neither
log-orthopolic nor linear-orthopolic size allocation, and not a unique mechanism.
Broad uncertainty, slightly extrapolated/negative baseline estimates and the
common optical-noise assumption remain explicit. Method, batch and date are
confounded. Design **55b3970** precedes calibration, implementation **8c7f60a**
and independently verified forecasts **68694fd** precede numerical targets.
Qualification, forecasts, results, source audit and both figures replay
byte-for-byte. Independent transfer verification checks **7,496 quantities**;
separate source decoding matches all released cells exactly. **662 tests** and
`make all` pass; registry **44 runs / 1,128 references**, with the preceding
43 entries byte-preserved. Main 4.6 and supporting S5.18 retain the result.
The main article stays **12 pages** after condensing detail retained in the
supporting material, now **62 pages**. Both PDFs are visually checked, have no
typesetting warnings and reproduce byte-for-byte from committed sources.
Next seek the separately specified
pair-to-network topology intervention with independent geometry and absolute
stocks; do not refit these exposed targets as confirmation.

**21 October — membrane qualification passes:** design **55b3970** was
committed and pushed before numerical optical-standard, earlier-trajectory or
target-baseline access. The frozen optical, baseline, finite-rate and stock
gates all pass for the 96 earlier observations and eight later baseline inputs.
Effective conductances are **0.131–0.181 mL/h**, with broad 99% intervals;
stock F=**0.26688**, p=**0.98244** under the declared common optical-error model.
That non-rejection is not precise evidence of conservation: only five standards
per run supply three error degrees of freedom. Independent polynomial-root,
observation-covariance and ODE calculations verify **2,854 quantities**, maximum
absolute difference **5.85e-12**. All **56 later responses remain unread**.
The 22 October implementation adds the already fixed forecasts, all benchmarks,
the full shared optical/baseline covariance and separate rate/timing diagnostics.
Synthetic tests and independent ODE/complex-step checks precede target access.
Next commit the implementation, verify and commit forecast bytes, then release
the 56 later observations. This is a conditional
diffusion-model transfer using compartment volume, neither log-orthopolic nor
linear-orthopolic size allocation. The registry and manuscripts are unchanged
pending the transfer result. See the
[protocol](membrane-exchange-protocol-2026-10-20.md).

**20 October — usable exchange archive located; observation argument refined:**
the [follow-up audit](exchange-source-followup-2026-10-20.md) identifies raw
both-chamber measurements for four automated membrane pairs and four later
manual pairs with matching chemistry, plus independent optical standards.
The retained public ZIP matches its publisher checksum; a design-only reader
verifies 96 calibration and 64 potential target records without exposing their
response values. This supports developing an **effective-conductance transfer
between pairs**, not the five-node topology test. Sampling removal, optical
intercept treatment, uncertain stirring/timing and misleading thickness units
are explicit; no response was fitted and no protocol is yet frozen.
The [observation note](exchange-observability-2026-10-20.md) corrects an overly
broad implication of the earlier counterexample: loss alone cannot populate
an initially empty recipient. It derives sharp total-retention bounds that
can reject loss-only explanations of positive share trajectories. Sixteen
analytic examples agree with independent linear programs to **1.12e-16**;
continuous loss integration agrees to **2e-13**. These are methodological
checks, not new empirical evidence. The original droplet inventories still
do not identify the raw pair/network series. Ordinary volume-weighted
compartments are neither log-orthopolic nor linear-orthopolic size allocation.
Next freeze optical and physical qualification, estimators and comparisons
for the new pair archive before calibration. All **612 tests pass**; registry
verification retains **43 / 1,086**, and all 17 new original-source hashes
verify. The design inventory reproduces byte-for-byte. Article PDFs remain
unchanged; full analysis regeneration was not needed for this qualification.

**19 October — next mechanism test specified, sources audited:** the
[exchange-design note](equalization-release-design-2026-10-19.md) turns the
current mechanism into a pair-to-five-compartment forecast. With equal volumes
and matched edge conductances, the slow relaxation time must increase by
**3 + sqrt(5) = 5.23607**, with no target kinetic fit. This is an analytic
model consequence, not a new observed result or a unique law prediction.
An exact counterexample shows that differential losses without exchange can
produce the same normalized trajectory as true equalization. Common fractional
loss cancels, so normalization alone neither invalidates nor validates a study.
The [source audit](equalization-source-audit-2026-10-19.md) finds real optical-trap
data but no qualifying allocation-release design; a droplet network is a closer
mapping, with raw fluorescence/geometry and loss controls still unidentified.
An accessible chip workbook concerns an open outlet, not a closed allocation.
No experimental response arrays were acquired or fitted; published numerical
summaries were exposed and recorded. Analytic checks pass. Registry **43 /
1,086**, tests **612**, and article PDFs remain unchanged. Next qualify raw
pair/network measurements or a genuine release cohort before freezing a test.

**17–19 October — speech-capacity transfer complete:** independent written-corpus
entropy improves [speech-duration forecasts](speech-capacity-results-2026-10-17.md)
from seven Indo-European calibration languages to ten languages in eight other
families. Inferred capacity is **40.40 bits/s**; primary language log MAE is
**0.07411**, with gains of **52.00%** over constant syllabic rate, **48.85%**
over unigram entropy, **21.47%** over a fitted power and **27.38%** over
same-text duration. All frozen rules pass. This is an average language-level
result: individual errors can cancel, and Thai's discrepancy factor is 1.20144.
Hierarchical counting measure balances families, languages, speakers and available
texts; this is neither log-orthopolic nor linear-orthopolic size allocation.
The established equal-information-rate account and publication aggregates were
known; the result does not identify metabolic costs or a unique orthopolity
mechanism. Uneven missing-text coverage, rounded entropy uncertainty and the
2,288 archive rows versus 2,265 in the article remain qualifications.
Design **eeab4d3** preceded calibration; verified forecasts **26b78d8** preceded
all 1,499 numerical target durations. Independent calculation checks **25,472
quantities**; forecasts, scores, verification and figure replay byte-for-byte.
**612 tests** and `make all` pass; registry **43 runs / 1,086 references**,
preserving the earlier 42 entries. Main 4.4 and supporting S5.17 carry the result.
The main article remains **12 pages** after condensing repeated biological
details retained in supporting material, now **60 pages**. Both PDFs are
visually checked, build without typesetting warnings and reproduce byte-for-byte.
The [foraging audit](human-source-qualification-2026-10-17.md) remains stopped
before participant access: fixed repeated blocks do not supply the proposed
cost intervention or a distinct allocation prediction. The first pass through
the requested domain sequence is complete. Next seek a separate cohort or
constraint intervention with predictions that distinguish competing mechanisms;
do not fit a correction to these exposed speech targets and call it confirmation.

**16 October — biological assay transfer complete:** the
[new-protein comparison](burden-transfer-results-2026-10-16.md) calibrates
twelve mKate initiation variants and predicts ten new protein constructs from
separate extract assays. Family-balanced MAE is **0.10184**, versus **0.09464**
for direct assay transfer. The fitted reciprocal correction narrowly misses
the frozen **0.10** accuracy limit and fails the required advantage over three
of four alternatives. Direct transfer is the same reciprocal family at k=1:
this limits the fitted environment correction, not the entire functional form.
Seven families define the counting measure; this tests neither log-orthopolic
nor linear-orthopolic size allocation or an independently assayed absolute
resource cost. Five assay inputs extrapolate; shared input errors are unpropagated.
Design `b1dcb08` precedes calibration; forecasts `bef1f23` precede all ten
numerical cell responses. Published qualitative outcomes were known.
Independent verification checks **334 quantities**; forecasts, results,
verification and figure replay byte-for-byte. Source spreads match sample SD
despite SEM captions; conflicting incubation descriptions remain unresolved.
**604 tests** and `make all` pass; registry **42 runs / 1,061 references**,
with all previous 41 entries preserved. Main 4.3 and supporting S5.16 retain
the result. The article remains **12 pages**, supporting material **59 pages**,
with visual checks and no typesetting warnings. Next in the requested domain
order: a human/language intervention with independent costs or constraints.
The [preliminary source leads](human-prediction-source-leads-2026-10-16.md)
confirm accessible human-foraging and speech-duration archives. Prioritize the
foraging task's programmed constraints; no participant outcome arrays were
opened and no new human test is yet qualified. Completed biology and PDFs are
pushed through `b41968d`.

**15 October — natural constraint transfer complete:** the
[narrow-to-wide channel study](grain-channel-results-2026-10-15.md) calibrates
19 old sphere runs and predicts all nine wider-channel sphere/gravel runs.
Balanced MAE is **0.04751**, versus **0.08283** without shape correction and
**0.20859** with hydraulic-radius correction: gains of **42.6% and 77.2%**.
The frozen rules pass, but the old-maximum accuracy tolerance exceeds every
wide observation; lowest-flux errors exceed fourfold. Separate old-material
fits perform better (MAE **0.04297**). Pooling 29 old runs gives MAE 0.03478,
with only 19.6% shape gain. Shared input uncertainty is not propagated.
This is useful established-model constraint transfer, not neutral
log-/linear-orthopolic size allocation or a new universal-law confirmation.
Design `290acd9` precedes calibration; forecasts `e86cffc` precede evaluation.
Published qualitative outcomes and one numerical target were already exposed;
eight target values were numerically withheld. Thirty public source files,
29 publisher checksums, physical predictor qualification and source conventions
are retained. Independent calculation verifies **2,467 quantities**; forecasts,
results, verification and figure replay byte-for-byte. **598 tests** and
`make all` pass; registry **41 runs / 1,042 references**, with the earlier 40
entries byte-preserved. Main section 4.6 and supporting S5.15 carry the result.
The article remains **12 pages**, supporting material **57 pages**; both were
rebuilt and visually checked. Repeated cell-cycle detail stays in S5.6, and
merged bibliography entries were repaired. Su's separate tracking archive does
not qualify the proposed independent collision-cost prediction.

**Broader nature, 14 October — qualification complete:** the
[sand-transport design](saltation-qualification-results-2026-10-14.md) fails
its frozen discrimination gate in all six primary scenarios. Using 107 earlier
and 53 later Oceano wind intervals, correct selection of linear versus 3/2
transport is only **54.6–67.2%** at synthetic CV=0.5; the requirement was 80%
in every scenario. Both laws are recovered without noise. Design `bdc1b78`
preceded the 12,000 synthetic datasets; **no numerical sand-response arrays
were read or fitted**. Independent reconstruction checks 24,000 scores and
144 representative fits, 32,184 numbers total. Result, summary, verification
and figure replay byte-for-byte; **591 tests pass**. The registry now contains
**40 runs / 993 references**, preserving all previous 39 entries. This is a
design limitation under specified scenarios, not a rejection of either
physical law or a direct log-/linear-orthopolic allocation test. It stays in
the research record; the article and supporting PDFs retain their existing
12/55-page content. The [source audit](natural-source-audit-2026-10-14.md)
records other accessible leads; further work should prioritize separately
measured grain incidence/cost or a controlled resource intervention. The
[subsequent particle-tracking audit](natural-next-design-2026-10-14.md)
downloaded Su's original workbook but leaves independent collision costs
unqualified; published and text-encoded Table 1 aggregates are exposed.
It also records the original wind-angle convention's dependence on transport
context. Neither follow-up changes the frozen simulation or its stop rule.
`make all` passes; historical numerical/rendering noise was discarded.

**Latest chemistry result, 14 October:** the
[pure-to-mixture adsorption transfer](adsorption-results-2026-10-13.md) is
complete. Seventy-two pure calibration observations predict 90 component
targets at 45 mixture conditions. Shared-capacity Langmuir passes the frozen
engineering rule at all three temperatures: balanced MAE **0.247 mmol/g**,
versus **0.620 without competition** (60.1% gain) and **0.243 for IAST**.
Only **39/90** shared forecasts fall within reported observation U. Effective
capacities vary with temperature; 29 upper IAST extrapolations and a post-run
audit of lower calibration coverage remain explicit. The design `08efaa1`
preceded pure fitting; sealed forecasts `158a22c` preceded numerical mixture
evaluation. Published qualitative outcomes were known. Independent Gibbs,
variable-projection and composition-root verification checks 3,294 entries;
offline forecasts, results, verification, coverage audit and figure replay
byte-for-byte. Main 4.6 and supporting S5.14 carry the result. This adds a
useful chemical constraint transfer, without an advantage over established
adsorption theory or a demonstration of universal neutrality.
`make all` passes, including all 582 tests. The article remains **12 pages**
after removing repeated discussion and condensing biological detail already
preserved in the supplement; supporting material is **55 pages**. Both PDFs
were rebuilt and visually checked, with no typesetting warnings and matching
repeat-build hashes. All 38 earlier registry records are byte-preserved.

**Unified main, 9 October:** at the user's request, `py314-and-package-names`
was merged with the current `origin/main`, preserving both histories and using
the package layout for all runners. The suite now passes **612 tests**; the
registry verifies **43 runs and 1,086 file references**, including the Italian simulation,
retrospective chemostat diagnosis, independent-assay pilot, field-stock audit,
cantilever transfer, chemical competition, saltation design qualification,
grain/channel transfer, biological assay transfer and speech-capacity transfer. The broader programme and subsequent
studies are in [research-brief.md](research-brief.md) and
[ongoing-research.md](ongoing-research.md).

**Latest, 13 October:** the [cantilever transfer](cantilever-results-2026-10-13.md)
is complete. Cold-condition damping predicts hot-condition damping and mode
energy under a fixed local-loss model. Ten of eleven primary modes qualify
physically; thermal MAE is 74.00 K versus 78.94 K for uniform local loss on the
same 26 targets. One fit requires negative local dissipation; several others
miss strongly despite good damping predictions. A source point below its
published plotting range is retained, alongside the 295/300 K convention
conflict discovered before fitting. Design `0428b64` and forecasts `6733362`
precede numerical outcome evaluation; independent verification uses QR fitting
and spatial integration. Main section 3.3 and supporting S5.13 carry the result.
This is a useful constraint-transfer audit, not universal or blind confirmation.
Offline reproduction matches forecasts, results, verification and presentation
figure byte-for-byte. The rebuilt article remains 12 pages; supporting material
is 53 pages. Both were visually checked and repeat-build hashes agree.

**Requested research order:** physics, chemistry, broader natural phenomena,
biology, then human phenomena including language/culture. The
[physics-source audit](physics-candidate-audit-2026-10-12.md) retains the alternatives.
The first physics, chemistry, broader-natural, biological and human/language transfers are complete. The
saltation candidate remains stopped at simulation qualification; do not fit its
real responses or change its failed gate. Next prioritize a prediction with
independently measured costs or constraints and a compatible intervention that
distinguishes mechanisms. Further biological work needs independent physiological inputs;
do not tune a correction to the now-exposed ten protein targets and call it
confirmation. A later grain/channel follow-up needs shared
input uncertainty, a target-relevant tolerance and a separate cohort. Chemistry alternatives
remain in the [source audit](adsorption-source-audit-2026-10-13.md). Resolve
source and calibration conventions before fitting; a catalogue of familiar
formulae alone would add less than a discriminating prediction.

**Latest, 12 October:** the [field-quota audit](field-resources-results-2026-10-12.md)
matches separately assayed cyanobacterial quotas to ambient counts and bulk
chemistry. All **18 primary C/N comparisons**, from nine nominal sampling
matches at eight stations, fit the conservative partial-stock bound. Eight
additional date-offset records yield 15 C/N comparisons and one 5.5% carbon
excess. Incomplete group coverage makes compatibility permissive; this is not
community closure or an allocation test. The design was committed at `52d2cc2`
before numerical comparisons, and independent Decimal verification checks 391
quantities. A post-run Pacific phosphorus unit concern is retained explicitly:
the literal frozen calculation follows the printed uM label, but its nine P
comparisons remain physically unit-unqualified; no factor-1,000 correction was
applied. Article section 4.3 and supporting S5.12 include the result. Next work
needs independently specified allocation opportunities/constraints or a new
intervention, plus resolution of source conventions before expanding this cohort.

**12 October continuation:** two same-experiment public phosphorus archives
were acquired and a [locally frozen count-transfer pilot](paired-phosphorus-results-2026-10-12.md)
completed. Strict identity/completeness checks leave one calibration culture
and one test culture. Observed count is 34.9 million/mL; fixed quota predicts
5.55 million, independently assayed quota 4.24 million. Both miss the declared
accuracy target. Raw stock/quota accounting gives 4.11 times the calibration
count but 0.50 times the test count, so its cross-method offset does not transfer.
This is a measurement-compatibility limitation under the assumed sample matches,
not an equal-allocation test or a population-level rejection. The first freeze
at `83a8c36` stopped on a missing volume comparator; the pre-response amendment
at `1569c4f` removed that comparator, preserving the two cost predictions.
The main article and supporting section S5.11 include the result. Other
[accessible paired-resource candidates](paired-resource-candidate-audit-2026-10-12.md)
are recorded, with bulk and group-specific chemistry distinguished.
The [flare-ribbon test has now run](flare-ribbons-run-2026-10-09.md):
α = 3.163 [2.962, 3.457], registered verdict inconclusive, both predictions
excluded under the implemented uncertainty model. The full HydroLAKES archive
has now been analysed. [Lake results](lake-gyration-results-2026-10-09.md):
global ζ = 1.930 passes the original iid equivalence rule, but spatial
equivalence is not established; UK ζ = 1.441 triggers its departure rule,
while its spatial interval still includes 2.
The [local-geometry and catchment follow-up](lake-metric-followup-results-2026-10-09.md)
now gives ζ=1.859, iid [1.844,1.874], basin [1.785,1.924]. The original iid
equivalence disappears. Exact 2 is excluded under these resampling assumptions,
but the basin interval overlaps [1.9,2.1], so the follow-up rule is inconclusive.

The [seismic qualification](seismic-qualification-results-2026-10-10.md) is complete:
full catalogues and published memberships were acquired, then source/quality
choices were frozen at `6ae7a8c`. The sequence count falls 40→28→16→6 through
raw, quality, completeness and resolution gates. The minimum is ten; no b or
D2 was fitted. This is an eligibility limitation and does not favour either
hypothesis. Data access is no longer the barrier for this cohort.

The [next-source audit](seismic-candidate-audit-2026-10-10.md) acquired full CLASS,
HORUS and Northern California catalogues. CLASS/HORUS provides 295,193
unambiguous location/magnitude-provenance links; 347 ambiguous CLASS rows are
quarantined. Only 699 matched events have direct moment-tensor provenance
(at most three disjoint 200-event groups), so proxy calibration is necessary.
Four timestamp discrepancies were checked against INGV; official times agree
with HORUS. No physical clusters, completeness or response fits were calculated
for these new sources. The source audit leaves the 33-run registry unchanged.

The [Italian magnitude validation](italian-magnitude-validation-results-2026-10-10.md)
has now run under a design committed before the ensemble. It fails in 45 of 56
required synthetic scenarios, including 30 of 32 noiseless proxy cases. Empty
converted-magnitude bins can invalidate the registered uniform-bin correction;
exact source-bin integration confirms the large biases. The stop rule ends this
bounded Italian attempt before real sequence construction or Mc/b/D2 fitting.
This is a simulation finding, not a physical hypothesis test. The manuscript
now integrates the geometry outcomes, seismic eligibility and estimator limits.

## 1. What the authors intend

**10–11 October clarification and completion:** retain the exact title
*Orthopolity: a general law of resource allocation*, the general-law claim and
the ambition to establish it. Make the mathematical core, ideal mechanisms,
gravity/radiation, models and empirical consequences clear; move detailed
material to a companion document. Explain independently specified resource,
metric or constraint effects, and investigate actual failures. Further empirical
work is authorized. The [reorganized article](paper.md),
[supporting material](supporting-material.md), and [revision map](manuscript-revision-2026-10-11.md)
implement this instruction. `make paper` now builds both PDFs.

The [new chemostat diagnosis](chemostat-capacity-followup-results-2026-10-11.md)
finds that **8/12 primary vessels** exceed a conservative two-resource
redistribution bound even with arbitrary nonnegative prices, measured
preliminary quota changes and every pooled-species mixture: **17/36** day/vessel
comparisons. Independent geometric verification reproduces all 144 entries.
This excludes fixed opportunities, the allocation family and transferred
point quotas jointly; it does not establish main-vessel physiology or a
statistical rejection. All outcomes were previously exposed, and the new
protocol freeze at `13374c5` is a retrospective diagnostic freeze. The earlier
forecast remains unsuccessful.

Positions stated by the lead author (Renato Fabbri), on behalf of himself and more senior
co-authors, in the 8 October 2026 session:

- **Orthopolity is true and general.** "Nature doesn't care about resources or their
  concentration, yielding that the more units concentrate resources, the less abundant they are."
  Departures, which are observed constantly, are imposed by the constraints real systems have.
- **Goal of the paper:** establish orthopolity as a general property of real systems. The authors,
  as physicists, regard it as a natural law; it may be better stated as a mathematical property.
- **Exponents need not be 1.** For example, $p(k)\propto k^{-3}$ means the underlying resource is
  related to $k$ in three dimensions, or to the 3.
- **Reading the resource after seeing the data is a strength.** The medium a system lives in can be
  interpreted as a resource, which can yield insight and powerful ways to treat the system.
- **Proposed programme:** take many natural laws and data sets that follow power laws, read each
  exponent as a "final resource" combining simpler resources, and look for regularities.
- **Terminology:** the adjective is *orthopolic* ([glossary.md](glossary.md)).
- **Workflow:** work directly on `main` (authorized 8 October 2026; the earlier branch
  `claude/modest-archimedes-mcgs34` is merged).

The assistant's assessments in this session repeatedly found weaker evidence than the authors'
position assumes. Both views are recorded below so that a later session neither overclaims nor
discards the authors' programme.

## 2. History

| Date | Work | Outcome |
|---|---|---|
| 9 Sep 2026 | Pilot analyses (earthquakes, flares, ocean, GLOSSAQUA), source audit, critical manuscript | [paper.md](paper.md): orthopolity as a conditional hypothesis; no natural law established |
| 8 Oct 2026 | First assessment | Rigorous and reproducible, but weak as a contribution: no live claim refuted, known results, physics tests repeat textbook criteria |
| 8 Oct 2026 | Research programme with adversarial review | [research-program.md](research-program.md): orthopolity as the long-residence limit of proportional growth; resource rule; pre-registered tests |
| 8 Oct 2026 | Glossary and terminology test | [glossary.md](glossary.md), `tests/test_terminology.py` |
| 8 Oct 2026 | Resource catalogue of 59 power laws | [resource-catalogue.md](resource-catalogue.md): a few rules, exponents as dimension counts under the log measure |
| 8–9 Oct 2026 | Four locally registered tests | [preregistered-tests.md](preregistered-tests.md): aftershock and flare runs inconclusive; global lake conditional equivalence; seismicity awaits qualified clusters |
| 9 Oct 2026 | Merge development branch into main and run lake continuation | Both histories preserved; global and separately frozen UK analyses completed; 430 tests and 31 registry entries verified |
| 9 Oct 2026 | Local lake geometry and hydrological uncertainty follow-up | 1.43M polygons processed; ζ=1.859, basin [1.785,1.924]; declared equivalence unestablished; 442 tests and 32 registry entries verified |
| 10 Oct 2026 | Frozen Southern California sequence qualification | 123,275 published events joined to original relocations; 6 eligible sequences versus minimum 10; no b/D2 fitting; 464 tests and 33 registry entries verified |
| 10 Oct 2026 | Italian calibration crosswalk and Northern California source audit | Three complete new sources; 295,193 unambiguous CLASS/HORUS links; direct-Mw-only route insufficient; identity issues retained; 473 tests pass |
| 10 Oct 2026 | Italian synthetic magnitude gate | 45/56 required scenarios fail; no real Italian b/D2 fit; 480 tests, 34 registry records |
| 10–11 Oct 2026 | Main article/support reorganization and chemostat failure diagnosis | Title/general-law ambition retained; technical details preserved; arbitrary C:N prices insufficient in 8/12 vessels under transferred quotas; 500 tests, 35 records |
| 12 Oct 2026 | Independent phosphorus assays, sample audit and count-transfer pilot | One qualifying test culture; measured quota worsens prediction; stock/quota/count calibration does not transfer; 508 tests, 36 records |
| 12 Oct 2026 | Sorted field quotas, ambient counts and bulk-stock compatibility | 18/18 primary C/N comparisons compatible; one slight excess in date sensitivity; P unit concern retained; 531 tests, 37 records |
| 13 Oct 2026 | Frozen cantilever damping-to-energy extrapolation | 10/11 modes physically admissible; 74.00 K thermal MAE vs 78.94 K geometry-only; strong mode failures retained; 558 tests, 38 records |
| 13–14 Oct 2026 | Pure-calibrated chemical competition transfer | 60.1% lower mixture MAE than omitting competition; IAST slightly better; all three engineering gates pass, measurement-scale errors and extrapolation remain; 582 tests, 39 records |
| 14 Oct 2026 | Sand-transport predictor-only simulation qualification | All six primary discrimination scenarios fail; 54.6–67.2% correct selection versus 80%; no real sand-flux fit; 591 tests, 40 records |
| 15 Oct 2026 | Grain-assay and hydraulic narrow-to-wide transfer | 42.6% shape and 77.2% wall-correction gains; permissive accuracy pass, low-flux failures and better material-label benchmark; 598 tests, 41 records |
| 16 Oct 2026 | Extract-assay to living-cell protein-capacity transfer | Fitted correction MAE 0.10184 vs 0.09464 direct; accuracy and joint advantage fail; 604 tests, 42 records |
| 17–19 Oct 2026 | Independent entropy predicts speech across language families | Primary log MAE 0.07411; all frozen rules pass; 52.00% gain over syllabic rate; known capacity account, not unique law evidence; 612 tests, 43 records |

## 3. Results to carry forward

**Definitions.** Log-orthopolic: equal resource per $d\ln k$; with resource $\propto k^d$, density
exponent $\alpha=d+1$. Linear-orthopolic: $\alpha=d$. Always state the measure.

**Mathematics** (known results, attributed in the documents):

- Vacuity: any power law is orthopolic for some resource ($q\propto k^{\alpha-1}$), so evidence
  comes only from resources identified independently.
- Proportional growth with entry and exit: $(\zeta-1)(\mu+\sigma^2\zeta/2)=\phi$, and in a
  stationary system $\phi=J_R/Q>0$, so $\zeta-1\approx1/(m\tau_{\rm res})$. Equal resource per log
  size is the long-residence limit (Reed 2001; Saichev, Malevergne and Sornette 2010).
- Catalogue rules: territory $\alpha=1+d_s/D_k$; transport $\alpha=1+w+z-d_F$; coordinate change
  $\alpha=1+\zeta/c$; martingale $\alpha=1+1/c$; proportional growth $\alpha\to2$; rate ratios.

**Empirical results in this repository:**

| Result | Value | File |
|---|---|---|
| USGS earthquakes, b (M ≥ 5.5) | 0.998 [0.973, 1.024] | `results/results.json` |
| Seismic moment, ζ | 0.666 [0.649, 0.683] (top-heavy) | `results/resource_choice.json` |
| Rupture area (converted proxy), ζ | 0.998; 1.36 [1.29, 1.44] above M 6.7 | `results/resource_choice.json` |
| GOES flare fluence, α | 2.13 [2.03, 2.22] raw; 1.90 [1.82, 1.99] background-subtracted | `results/resource_choice.json` |
| Ocean biomass spectrum | ζ ≈ 1.04 (Hatton et al. 2021) | `results/independent.json` |
| GLOSSAQUA median NBSS slope | −1.015, study-block interval [−1.100, −0.990]; equivalence not established | `results/independent.json` |
| Gibrat simulation | ζ follows the law; 0.988 ± 0.010 at φ = 0 | `results/gibrat.json` |
| Rule cases | 17 of 25 within the observed range | `results/resource_catalogue.json` |
| Catalogue grades (59) | 23 derived, 15 motivated, 18 suggestive, 3 numerology or none | `results/resource_catalogue.json` |
| Chance match, quarters at ±0.1 | 90% of exponents in [1, 4.5] | `results/resource_catalogue.json` |
| Aftershock productivity (pre-registered) | α = 0.63 [0.51, 0.71]; 0.90 [0.76, 0.97] with rupture-length windows; area (1.0) and moment (1.5) both excluded | `results/aftershock_productivity.json` |

Literature compilation of 49 exponents: [zeta-compilation.md](zeta-compilation.md). Stocks that
grow proportionally sit near ζ = 1; event catalogues and cascades mostly below 1.

| New continuation | Value | File |
|---|---|---|
| Flare ribbon area, density α | 3.163 [2.962, 3.457], both proposed exponents excluded | `results/flare-ribbons-2026-10-09/result.json` |
| Global lake radius, survival ζ | 1.930; iid [1.919, 1.941], Country [1.595, 2.030] | `results/lake-gyration-2026-10-09/result.json` |
| UK lake radius, survival ζ | 1.441; iid [1.191, 1.714], grid [1.166, 2.009] | `results/uk-lake-gyration-2026-10-09/result.json` |
| Global local-geometry radius, survival ζ | 1.859; iid [1.844,1.874], matched basin [1.785,1.924] | `results/lake-metric-followup-2026-10-09/result.json` |
| Southern California b/D2 eligibility | 6 sequences pass, minimum 10; no fitted response or hypothesis preference | `results/seismic-qualification-2026-10-10/result.json` |
| Italian magnitude prerequisite (simulation) | 45/56 required scenarios fail; real Italian sequence/response fitting not run | `results/italian-magnitude-validation-2026-10-10/summary.json` |

## 4. Current assessment

The speech transfer adds an independent informational predictor that improves
on all four declared alternatives in a fixed family split. It makes the value
of specifying a resource before a target response concrete. The inferred
capacity account is established in the source literature; this comparison does
not distinguish its mechanism from orthopolity or establish neutral allocation.
Taken with chemical competition and the failed biological correction, it gives
the article useful predictive successes and informative limits. The next
scientific gain should distinguish mechanisms or explain a departure with new
inputs and unused outcomes, rather than accumulate another familiar exponent.

The chemistry study adds a substantial, real-data prediction gain from including
independently calibrated competition. It passes its declared finite-accuracy
criterion, while IAST performs slightly better and measurement-scale discrepancies
remain. This strengthens the framework's concrete account of constrained
allocation. It does not establish a new advantage beyond known adsorption
physics or settle the law's broad neutral-allocation claim.

The cantilever study now adds real-physics extrapolation with both conditional
successes and clear local-model failures. Its global damping/thermal mismatch
makes spatial constraints testable, while the modest aggregate improvement and
source qualifications prevent treating it as decisive general-law evidence.

The unified repository contains mathematical foundations, explicit mechanisms,
resource-transfer applications and negative or qualified empirical comparisons.
The [research brief](research-brief.md) explains the general-law programme;
[ongoing research](ongoing-research.md) connects its broader studies.

- Catalogue matches alone do not identify resources or independently establish
  a law; several listed exponents remain unverified.
- Aftershock and flare registered decision rules are inconclusive. Their primary
  intervals exclude both specified rival readings under the implemented analyses.
- Global lake ζ is practically equivalent to 2 under its declared iid margin,
  but Country uncertainty does not establish equivalence and the basin interval
  is absent from that original analysis. The literal script's positive verdict
  remains recorded. Its local-geometry follow-up moves ζ to 1.859 and removes
  iid equivalence. The basin interval excludes exact 2 but overlaps the margin,
  so the follow-up is inconclusive under its frozen rule. LAEA and geodesic
  AEQD agree; 379 invalid selected polygons, 31 unmatched outlets and an iid
  goodness-of-fit diagnostic (p=0.014) prevent a fully qualified positive claim.
- The separately frozen UK replication triggers its either-interval departure
  rule, but its spatial interval includes 2. It is not a robust spatial rejection.
- The seismic source/quality supplement fails the minimum-ten eligibility gate.
  Location errors reduce 16 sufficiently populated sequences to six with a usable
  distance span. The error proxy can be conservative; unknown covariance,
  magnitude-dependent memberships and nonuniform magnitude scales limit a future
  physical comparison. Neither prediction has been tested on this real cohort.
- The manuscript has been substantially developed on the merged branch; the
  earlier claim that it still has only September's framing is superseded.
- The Italian proxy route fails a necessary synthetic magnitude-estimator gate.
  This does not reject either b/D2 relation. A source-bin likelihood helps in
  noiseless single-source simulations but remains unvalidated for detection,
  measurement errors and shared calibration uncertainty. No automatic estimator
  replacement or real-data rerun is pending.
- Independent field quotas clear a conservative C/N stock prerequisite for
  nine nominal sample matches. Only three contain both cyanobacterial groups,
  so compatibility does not establish community closure or a binding resource.
  Pacific P remains unit-unqualified after numerical inspection. There is still
  no independently justified equal-opportunity measure for a natural-community
  allocation test; fitting it from the observed counts would be circular.

## 5. Next steps, in priority order

**10 November consolidation is complete:** the full replay and joint manuscript
review above supersede the pending BioMe repair and review task below. Remaining
submission work requires actual author/declaration information, resolution of
the recorded data notices and a venue-specific check. For new empirical work,
use the [storage readiness decision](storage-intervention-readiness-2026-11-10.md)
to qualify a specific new input package; no currently retained candidate clears
its necessary gates. Do not interpret a repaired computational replay as repaired
physical eligibility or reopen a closed search without new measurement information.

**The first author-directed domain sequence is complete:** physics, chemistry,
broader-natural, biological and human/language conditional forecasts are retained.
Seek an independent cohort or intervention with separately measured costs or
constraints and a prediction that distinguishes mechanisms. The speech result
transfers a known capacity account; its target residuals are now exposed.
The [19 October design](equalization-release-design-2026-10-19.md) now specifies
a pair-to-network kinetic forecast and the absolute-stock/loss controls needed
to identify exchange. The [completed pair transfer](membrane-exchange-results-2026-10-22.md)
is useful but slightly worse than empirical interpolation. A network topology
change remains a distinct untested prediction; prioritize its qualification over another capacity fit.
The [25 October refinement](storage-intervention-design-2026-10-25.md)
adds a more direct endpoint contrast: change storage at fixed budget and compare
the whole allocation vector with a separate coupling-only control. Complete
independent constitutive curves distinguish models that agree at baseline and
in local kinetics. The newly accessible circuit/wall archives are retained in
the [source audit](storage-source-audit-2026-10-25.md), but neither supplies
that closed intervention. Prefer a genuinely discriminating allocation forecast
over an additional nominal driven-response fit.
The [23 October source audit](topology-source-audit-2026-10-23.md) records the
bounded thermal, electrical and droplet search. The
[storage qualification](topology-storage-2026-10-23.md) requires independent
connector capacities or a separate common-mode calibration; matching pair
contrasts and observed conservation alone do not establish the reduced graph.
The biological assay transfers information, but its fitted correction fails;
further work must distinguish an independent resource measurement from an
inferred workload proxy. Preserve all ten now-exposed outcomes. The
grain/channel study adds relative predictive improvement but a weak absolute
accuracy gate; a later extension needs separate data and shared-input uncertainty. Require independent resource/constraint
inputs, a genuine unused observable, competing predictions and reachable data;
do not count mass-balance identities or target-calibrated equilibrium constants
as confirmation. The cantilever follow-up would require independently measured
spatial dissipation or resolved raw calibration, not extra fitting flexibility.
The saltation design fails before actual-response fitting. Its original data are
accessible, but the fixed chronological comparison selects rival laws poorly
under the declared variability. Preserve that stop; seek separately measured
particle motion/incidence or an independently justified intervention.
The [particle-tracking follow-up](natural-next-design-2026-10-14.md) lists
specific reachable archives and missing cost/replication information. Do not
use accepted feed/output equality or track-derived flux identities as independent
tests; Su's Table 1 aggregate outcomes are already known.
The existing candidate repairs below remain available in that sequence.

1. **Turn a failure explanation into a new prediction.** The chemostat bound
   rules out price adjustment alone under the recorded assumptions. Seek
   elemental quotas measured in the same mixed vessels and information about
   changing grazing/opportunities. A new model must predict an independent
   trajectory or intervention; transferred preliminary assays are not a proven
   physiology envelope. Alternatively, identify an independently eligible natural
   allocation regime with measured resources and a calibrated observation design.
   The current retrospective result must not be promoted to blind confirmation.
   The new same-experiment phosphorus pilot already tried independent single-cell
   costs, but fails measurement transfer with only one eligible target culture.
   Do not rescue it by relabelling cells, averaging only detected phosphorus
   values, or fitting a new target-specific calibration. Resolve sample identity,
   assay compatibility and uncertainty before an expanded prediction. The
   sorted-cell [field route](field-resources-results-2026-10-12.md) now has an
   audited ambient-count crosswalk and compatible primary partial C/N stocks.
   Before an allocation prediction, establish independent opportunity/constraint
   information and a binding-resource interpretation; two named taxa do not
   automatically constitute equal opportunities. Resolve date/aliquot conventions
   and Pacific P units before broadening the source join. Preserve its literal
   frozen results and post-run unit qualification.
2. **Resolve the seismic observation model before another real test.** Both the
   six-sequence Southern California eligibility finding and the failed Italian
   synthetic prerequisite are complete and retained. A new design would need
   source-aware bins, detection and shared calibration uncertainty, or a narrower
   independently justified homogeneous cohort. Validate it before freezing
   physical sequence/event/identity conventions and running qualification. Direct
   moment estimates alone cannot supply ten groups in the present crosswalk.
   Do not relax gates or promote the noiseless grid diagnostic automatically.
   The required D2 contrast remains unassessed; more data hosts are not the
   immediate remedy. See [validation results](italian-magnitude-validation-results-2026-10-10.md).
3. **Explain the lake departure with independently justified inputs.** Physical
   geometry and hydrological uncertainty have now been evaluated. Source
   topology, mapping completeness and classification remain unresolved. The
   declared Lake_type1 point sensitivity is already known (ζ=1.975); it cannot
   be promoted to a new blind confirmatory test. Preserve all completed outputs.
4. **Follow up aftershocks** with finite-fault rupture windows under a new protocol,
   disclosing the earlier result. Wildfire allocation is another available-data
   route requiring a separate resource and held-out prediction design.
5. **Carry forward the completed joint manuscript review.** The
   [10 November review](manuscript-evidence-review-2026-11-10.md) supplies the
   claim-to-evidence map and completed corrections. Main
   Sections 2–3 develop the exact and physical content; Section 4 assesses
   predictions, including the new diagnosis; Section 5 distinguishes explanations
   from failures. Full comparisons and derivations remain in S1–S5. The
   [revision map](manuscript-revision-2026-10-11.md) resolves historical section
   numbers and records interpretation corrections. Preserve the general-law
   claim and scope-specific evidence; build both PDFs after manuscript changes.
6. **Submission work:** reconcile attribution, data notices, authorship and venue
   requirements recorded in the broader handoff and roadmap.

## 6. Conventions and environment

- Terminology and measures: [CLAUDE.md](../CLAUDE.md), [glossary.md](glossary.md).
- Evidence standard: an exponent match counts only if the resource and inputs were fixed before the
  exponent was examined and the reading passes a second, different prediction. Grades:
  derived, motivated, suggestive, numerology. Source tags in documents: verified, repository result,
  own derivation, unverified.
- `make install` then `make all` verifies frozen inputs, runs 711 Python and
  27 JavaScript tests, regenerates the legacy analyses and executes its declared
  later audit/replay targets. The [10 November record](reproduction-2026-11-10.md)
  documents a complete successful run and the explicit BioMe numerical replay
  policy. Other frozen studies have named replay targets;
  `make membrane-exchange` replays the pair study to a fresh STUDY_OUTPUT_ROOT;
  `make speech-capacity` retains the preceding language comparison.
  `make burden-transfer` and `make grain-channel-transfer` retain the preceding comparisons.
  The September results were produced with Python 3.11; results
  added on 8–9 October (Gibrat, resource choice, catalogue, aftershocks) with Python 3.13 and the
  pinned packages. Other versions change the older files by at most about $4\times10^{-8}$
  relative. Do not commit such noise; restore those files with `git checkout -- <file>`.
- Raw inputs in `data/raw` are frozen and checksummed; analyses never download.
- The registering session had restricted source access. The 9 October local
  continuation acquired full public datasets using approved network access;
  acquisition receipts distinguish full files, samples and metadata-only reads.
- `make seismic-qualification` reproduces eligibility to `build/reproductions`;
  `make restore-seismic-sources` restores missing raw catalogues by checksum.
  The full registered b/D2 response calculation was not run because only six
  sequences pass. No outcome-dependent estimator or threshold adjustment is pending.
- `make seismic-candidate-audit` reproduces the Italian source crosswalk and
  Northern California inventory without fitting. `make restore-seismic-candidates`
  restores exact raw inputs; later changes at the rolling HORUS URL fail hashes.
- `make italian-magnitude-validation` reproduces the 72-cell synthetic check to
  an empty output directory under `build/reproductions`. It refuses to overwrite
  completed runs. No real earthquake rows enter this calculation.
- `make chemostat-capacity` reproduces the completed conditional diagnosis,
  verifies it independently, and renders its figure in an unused build directory.
  The new source/protocol freeze is `13374c5`; no network access is required.

## 7. Document map

| Status | Documents |
|---|---|
| Current | this file; [preregistered-tests.md](preregistered-tests.md); [glossary.md](glossary.md); [research-program.md](research-program.md); [resource-catalogue.md](resource-catalogue.md); [zeta-compilation.md](zeta-compilation.md); [references.md](references.md); [concept.md](concept.md) |
| Evidence and audit history | [evidence.md](evidence.md); [source-audit.md](source-audit.md); [lake results](lake-gyration-results-2026-10-09.md) |
| Latest lake follow-up | [metric/basin results](lake-metric-followup-results-2026-10-09.md); [frozen protocol](lake-metric-followup-protocol-2026-10-09.md); [basin sources](hydrobasins-source-2026-10-09.md) |
| Latest seismic qualification | [results](seismic-qualification-results-2026-10-10.md); [frozen supplement](seismic-qualification-protocol-2026-10-10.md); `results/seismic-qualification-2026-10-10/` |
| Natural transport design qualification | [failed simulation gate](saltation-qualification-results-2026-10-14.md); [protocol](saltation-qualification-protocol-2026-10-14.md); [source audit](natural-source-audit-2026-10-14.md) |
| Speech-capacity transfer | [results](speech-capacity-results-2026-10-17.md); [protocol](speech-capacity-protocol-2026-10-17.md); [human-source audit](human-source-qualification-2026-10-17.md) |
| Membrane-pair transfer | [results](membrane-exchange-results-2026-10-22.md); [protocol](membrane-exchange-protocol-2026-10-20.md); [source audit](exchange-source-followup-2026-10-20.md) |
| Network prediction qualification | [source audit](topology-source-audit-2026-10-23.md); [link-storage counterexample and calibration repair](topology-storage-2026-10-23.md); supporting S5.19 |
| Next seismic inputs | [source/calibration audit](seismic-candidate-audit-2026-10-10.md); `data/seismic-candidates/2026-10-10/` |
| Italian magnitude prerequisite | [failed validation](italian-magnitude-validation-results-2026-10-10.md); [frozen design](italian-magnitude-validation-protocol-2026-10-10.md); `results/italian-magnitude-validation-2026-10-10/` |
| Unified manuscript and programme | [paper.md](paper.md) and `paper.pdf`; [supporting-material.md](supporting-material.md) and `supporting-material.pdf`; [revision map](manuscript-revision-2026-10-11.md); [research-brief.md](research-brief.md); [ongoing-research.md](ongoing-research.md) |
| Chemostat failure diagnosis | [result](chemostat-capacity-followup-results-2026-10-11.md); [frozen protocol](chemostat-capacity-followup-protocol-2026-10-10.md); `results/chemostat-capacity-followup-2026-10-10/` |
| Still applicable scope limits | [not-worth-pursuing.md](not-worth-pursuing.md) (cosmological, social and normative claims) |
| Raw provenance | [archive/2026-10-08/](archive/2026-10-08/README.md): full research dossiers, paper design (resource rule, gates, candidate datasets, falsification criteria), hostile referee report, fact-check, and the complete catalogue workflow output |
