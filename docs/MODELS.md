# Mathematical and Computational Models

## 1. Percolation baseline

A common empirical conductivity model above a critical volume fraction is:

`sigma(phi) = sigma_0 * (phi - phi_c)^t, phi > phi_c`

where `phi_c` is the process- and morphology-specific threshold and `t` is an effective critical exponent. Do not assume a universal threshold or fit this law across an unjustified range. Include uncertainty and compare against alternative models.

## 2. Random geometric/resistor networks

Represent particles or conductive domains as nodes. Edges represent conductive contacts or tunnelling links. Edge conductance can depend on separation, orientation, contact area, junction chemistry, and pressure. Compute connected components and spanning probability first; then solve Kirchhoff equations for effective conductance. Add stochastic edge removal to model defects and compare network redundancy.

The current Python implementation is only a square-lattice site-percolation sanity check. It is not yet a geometric or resistor-network model.

## 3. Electrochemical state dynamics

A general state-space representation:

`x[t+1] = f(x[t], u[t], T[t], eta[t])`
`y[t] = g(x[t], u[t]) + epsilon[t]`

where x is latent material state, u is applied input, T is temperature, eta represents stochastic/process disturbances, and y is measured response. State identifiability and confounding must be tested experimentally.

## 4. Reservoir computing

Let measured transient features form state matrix X. Fit a transparent regularized readout:

`W = argmin_W ||X W - Y||_2^2 + lambda ||W||_2^2`

Use temporally separated train/validation/test sets. Prevent leakage across traces from the same physical run. Report task metrics and material stability separately.

## 5. Healing metric

For a larger-is-better performance measure:

`H = (P_recovered - P_damaged) / (P_baseline - P_damaged)`

H=0 indicates no recovery relative to the measured damage interval; H=1 indicates return to baseline. Values outside [0,1] are possible and should not be clipped. Always publish raw values and uncertainty.

## 6. Multi-objective optimization

Maintain a Pareto set over conductivity, ionic transport, mechanical integrity, capacity, cycle life, healing, process energy, cost, and tolerance envelope. Preserve raw metrics. Only introduce weighted scores after explicit stakeholder utility and sensitivity analysis.

## 7. Model validation ladder

1. Unit tests and analytical limiting cases.
2. Seeded stochastic reproducibility.
3. Parameter sensitivity and convergence.
4. Calibration against measured data.
5. Held-out validation across independent batches.
6. External replication where feasible.
