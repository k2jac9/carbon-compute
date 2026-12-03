# Carbon Compute & Adaptive Materials (CCAM)

Research programme investigating whether heterogeneous carbon and hybrid materials can be engineered into robust electronic, electrochemical, computational, and structural systems through controlled network topology and adaptive interfaces.

**Status:** research scaffold / computational baseline. No material-performance claims are implied by the simulations in this repository.

## Research thesis

Can bounded feedstock heterogeneity be tolerated by designing conductive network topology, interparticle interfaces, and recoverable material architectures rather than requiring every input particle to meet an idealized purity specification?

We distinguish:
- **Feedstock tolerance** from arbitrary impurity tolerance.
- **Self-organization** from uncontrolled aggregation.
- **Damage tolerance** from measured healing.
- **Electronic conduction** from ionic transport.
- **Conductive networks** from active switching devices.
- **CO₂ utilization** from net carbon removal; lifecycle accounting is mandatory.

## Research tracks

1. **Adaptive carbon electronics:** carbon-black/graphite/CNT networks, percolation, nonlinear response, electrochemical state dynamics, physical reservoir computing.
2. **Self-healing energy materials:** silicon–carbon composite electrodes, dynamic binders, interface recovery, ion/electron transport.
3. **Adaptive structural materials:** carbon/mineral composites, conductive cementitious systems, embedded sensing and electrochemical storage.

## First validation sequence

- E0: validate measurement geometry, calibration, data schema, and batch provenance.
- E1: map conductivity against carbon loading for controlled carbon blends.
- E2: quantify topology and defect sensitivity.
- E3: add electrochemical interfaces only after dry-network baselines are stable.
- E4–E5: screen carbon–silicon binders and controlled damage/recovery.
- E6: evaluate measured material dynamics as physical reservoir states.

## Repository map

- `docs/RESEARCH_SPEC.md`: questions, hypotheses, scope, and gates.
- `docs/EXPERIMENTS.md`: experimental protocols and controls.
- `docs/MODELS.md`: mathematical and computational models.
- `docs/SAFETY.md`: handling, lab, and electrochemical safety.
- `literature/`: curated bibliography and evidence ledger.
- `data/schema/`: experiment metadata schema.
- `src/ccam/`: reproducible computational baselines.
- `tests/`: tests for model invariants and reproducibility.

## Quick start

Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest
python -m ccam.percolation --size 64 --probability 0.35 --trials 100 --seed 20261202
```

The first model is a **square-lattice site-percolation toy model**. It is a code and analysis baseline, not a quantitative predictor for real composite conductivity. Real systems require measured morphology, contact resistance, orientation, dispersion, porosity, and processing history.

## Research integrity

Every result must include raw data, processing code, units, calibration, sample geometry, batch identifiers, uncertainty, and failed runs. Do not report only best-performing samples. Initial material claims require at least three independently prepared batches and controls that isolate the proposed mechanism.

## Licence and governance

Repository visibility is intended to be private during early research. Before public release, choose a licence, review third-party datasets and paper metadata, remove sensitive lab or collaborator information, and publish only reproducible, non-confidential artifacts.
