"""Reproducible square-lattice site-percolation baseline.

This is a topology sanity check, not a quantitative composite-conductivity model.
"""
from __future__ import annotations

import argparse
import json
from collections import deque
from collections.abc import Iterable

import numpy as np


def spans_top_to_bottom(grid: np.ndarray) -> bool:
    """Return True if occupied sites connect the top and bottom boundaries."""
    if grid.ndim != 2:
        raise ValueError("grid must be a 2D array")
    rows, cols = grid.shape
    if rows == 0 or cols == 0:
        return False
    queue = deque((0, c) for c in range(cols) if bool(grid[0, c]))
    visited = set(queue)
    while queue:
        r, c = queue.popleft()
        if r == rows - 1:
            return True
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and bool(grid[nr, nc])
                and (nr, nc) not in visited
            ):
                visited.add((nr, nc))
                queue.append((nr, nc))
    return False


def run_trials(size: int, probability: float, trials: int, seed: int) -> dict:
    """Estimate spanning probability using seeded independent Bernoulli lattices."""
    if size < 1:
        raise ValueError("size must be >= 1")
    if not 0.0 <= probability <= 1.0:
        raise ValueError("probability must be in [0, 1]")
    if trials < 1:
        raise ValueError("trials must be >= 1")
    rng = np.random.default_rng(seed)
    successes = sum(
        spans_top_to_bottom(rng.random((size, size)) < probability)
        for _ in range(trials)
    )
    estimate = successes / trials
    z = 1.959963984540054
    denom = 1.0 + z * z / trials
    centre = (estimate + z * z / (2.0 * trials)) / denom
    half = z * np.sqrt(
        estimate * (1.0 - estimate) / trials + z * z / (4.0 * trials * trials)
    ) / denom
    return {
        "model": "square_lattice_site_percolation",
        "size": size,
        "probability": probability,
        "trials": trials,
        "seed": seed,
        "spanning_successes": int(successes),
        "spanning_probability": estimate,
        "wilson_95_interval": [max(0.0, centre - half), min(1.0, centre + half)],
        "limitations": [
            "binary site occupancy only",
            "no particle geometry or orientation",
            "no contact resistance or tunnelling",
            "not calibrated to measured material data",
        ],
    }


def main(argv: Iterable[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", type=int, default=64)
    parser.add_argument("--probability", type=float, default=0.35)
    parser.add_argument("--trials", type=int, default=100)
    parser.add_argument("--seed", type=int, default=20261202)
    args = parser.parse_args(argv)
    print(json.dumps(run_trials(args.size, args.probability, args.trials, args.seed), indent=2))


if __name__ == "__main__":
    main()
