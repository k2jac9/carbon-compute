# Experimental Plan

## E0 — Measurement and provenance validation

Before making materials claims, validate instrument calibration, sample geometry, electrode/contact configuration, environmental conditions, and the experiment data schema. Use reference materials where available. Document uncertainty and repeatability.

## E1 — Heterogeneous carbon percolation (first material experiment)

### Objective
Establish conductivity-versus-loading baselines and determine whether a blend of carbon morphologies changes the percolation transition or robustness at matched total conductive loading.

### Candidate formulations
- Matrix-only negative control.
- Carbon black.
- Carbon black + graphite.
- Carbon black + CNTs, only with appropriate enclosed powder handling and validated dispersion.
- Characterized heterogeneous carbon blend.

Use a clearly specified matrix and fixed mixing/curing protocol. Avoid changing matrix, filler loading, dispersant, and mixing energy simultaneously.

### Design
Use a pre-registered loading series spanning insulating through conductive regimes, refined adaptively after a pilot. Record **mass fraction and calculated volume fraction**, density assumptions, and uncertainty. Prepare at least three independent batches per formulation for initial screening.

### Measurements
- Four-point conductivity preferred; if two-point is used, document contact geometry and contact-resistance limitations.
- Sample dimensions, mass, density, porosity, moisture, and conditioning.
- Microscopy or other morphology characterization where available.
- Batch-to-batch variance and within-sample spatial variation.
- Controlled defect response only after baseline repeatability is established.

### Controls
Matrix-only, single-filler controls, matched total filler loading, consistent geometry, and process blanks. For CNT blends, include dispersion/process controls to separate chemistry from processing effects.

### Analysis
Plot log conductivity against volume fraction. Estimate the apparent threshold and critical exponent only where the model fit is justified. Report confidence intervals and model residuals. Compare formulations using matched loading and process conditions.

## E2 — Topology and defect tolerance

Create controlled defects in test coupons using a documented, repeatable method. Measure conductivity before damage, immediately after damage, and after any defined recovery or reprocessing. Use sham-treated controls. Quantify the defect geometry and its location relative to current flow.

## E3 — Electrochemical interfaces

Only after E1/E2 dry electrical baselines are reproducible, introduce electrolyte and electrode configurations. Measure impedance and transient responses with appropriate reference/counter electrodes and blank controls. Keep electronic and ionic pathways distinct; prevent short circuits.

## E4 — Carbon–silicon binder screening

Compare a conventional binder baseline with candidate dynamic/reversible binders. Hold silicon fraction, carbon additive, electrode loading, thickness, porosity, electrolyte, formation protocol, and cell design constant. Track capacity, Coulombic efficiency, impedance, expansion, and cycle retention.

## E5 — Controlled damage and recovery

Define damage before testing. Candidate damage modes include controlled mechanical deformation or reproducible cycling-induced degradation. Quantify recovered performance relative to baseline and damaged states. Include no-dynamic-binder controls and sham damage. Repeat recovery cycles to detect fatigue or one-time relaxation.

For a larger-is-better property P:
`H = (P_recovered - P_damaged) / (P_baseline - P_damaged)`
Report all three raw values; H can be misleading if the denominator is small or damage is negligible.

## E6 — Physical reservoir computing

Acquire repeated input-response traces from a material device under fixed conditions. Construct state vectors from measured transients. Start with ridge regression or another transparent linear readout. Compare with shuffled states, static features, and a conventional electronic baseline. Report task score, memory capacity, state conditioning, drift, noise, device-to-device variation, energy, and repeatability.

## Sample record minimum

Every sample needs a unique ID, formulation, lot IDs, exact masses, processing parameters, operator, date/time, geometry, conditioning, measurement instrument/configuration, calibration, raw-data URI/hash, analysis version, and deviations.
