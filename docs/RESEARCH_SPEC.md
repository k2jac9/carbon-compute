# Research Specification

## 1. Objective

Develop and validate materials architectures that preserve useful function despite **bounded and characterized** feedstock heterogeneity. The programme integrates computational materials science, network physics, electrochemistry, materials characterization, and device-level evaluation.

## 2. Primary research question

Can topology, interfaces, and adaptive/recoverable components make heterogeneous carbon-based composites functionally robust without demanding semiconductor-grade purity across the entire feedstock?

## 3. Hypotheses

- H1 — Network redundancy: hybrid carbon networks with complementary particle morphologies retain spanning conduction under a greater fraction of localized defects than single-filler controls at matched total conductive loading.
- H2 — Process-mediated tolerance: a measurable region of composition and process variation meets predeclared electrical and mechanical acceptance criteria.
- H3 — Adaptive interfaces: selected dynamic binders or interfacial chemistries recover a measurable fraction of electrical/mechanical performance after controlled damage.
- H4 — Material dynamics: electrochemical carbon interfaces can produce repeatable, controllable transient states useful for a narrowly defined physical-reservoir-computing task.
- H5 — Multifunctionality trade-off: conductivity, ionic accessibility, mechanical integrity, storage capacity, cycle life, and healing are coupled objectives; no single scalar metric should hide these trade-offs.

Each hypothesis must be tested against explicit null hypotheses and matched controls.

## 4. Scope and boundaries

Included:
- carbon black, graphite, CNTs, and characterized heterogeneous carbon blends;
- mineral/cementitious matrices and polymer binders;
- silicon-containing electrode composites;
- percolation, resistor-network, electrochemical, and reservoir-computing models;
- lifecycle and process-energy accounting for any CO2-derived feedstock.

Excluded from early claims:
- arbitrary impurity tolerance;
- commercial battery performance claims;
- claims that carbon conductivity alone creates transistor-like switching;
- claims of self-healing where only passive relaxation or reversible swelling is measured;
- claims of net CO2 removal without full lifecycle and permanence accounting.

## 5. Work packages

### WP1 — Feedstock and network characterization
Record particle-size distribution, morphology, surface chemistry, elemental composition, moisture, phase composition, density, and lot provenance. Select analytical methods based on the material and detection limits.

### WP2 — Conductive network physics
Measure conductivity versus filler volume fraction and processing conditions. Fit percolation models only over justified ranges. Quantify batch variance and defect sensitivity.

### WP3 — Adaptive electrochemical interfaces
After dry-network validation, study impedance, transient response, and state retention under controlled electrolyte, temperature, and cycling conditions.

### WP4 — Carbon–silicon electrode composites
Screen carbon scaffold and binder combinations. Track electronic connectivity, ionic transport, expansion, capacity retention, Coulombic efficiency, and interfacial impedance.

### WP5 — Physical reservoir computing
Use measured transient responses as states. Start with a regularized linear readout and simple reproducible tasks. Compare against shuffled-state and conventional electronic baselines.

### WP6 — Adaptive structural composites
Evaluate conductive cementitious/mineral composites for conductivity, mechanical properties, durability, sensing, and electrochemical storage only where the electrochemical mechanism is supported.

## 6. Evidence gates

A work package advances only when:
1. measurement methods are calibrated and documented;
2. samples and batches are independently prepared and traceable;
3. controls isolate the proposed mechanism;
4. raw data and analysis are reproducible;
5. uncertainty and failed runs are reported;
6. safety review is complete;
7. predeclared acceptance criteria are met.

Initial screening should use at least three independent fabrication batches. Replicate count must increase when variance or statistical power demands it.

## 7. Metrics

Electrical: conductivity/resistivity, anisotropy, contact resistance, percolation threshold, drift, noise.

Structural: density, porosity, tensile/compressive/flexural strength, modulus, fracture behavior, dimensional change.

Electrochemical: impedance, ionic conductivity, specific/areal capacity, Coulombic efficiency, rate response, cycle retention, self-discharge.

Healing: baseline, damaged, and recovered property; damage protocol; recovery stimulus/time; number of cycles; uncertainty.

Computational: code version, seed, parameter sweep, convergence, calibration error, prediction error, runtime, energy where measurable.

## 8. Decision rule

Use multi-objective analysis and Pareto frontiers. Do not collapse performance into a weighted score until stakeholder priorities and normalization are justified. Publish negative results and failed parameter regimes.
