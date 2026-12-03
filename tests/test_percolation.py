import numpy as np
import pytest

from ccam.percolation import run_trials, spans_top_to_bottom


def test_vertical_path_spans():
    grid = np.array([[1, 0, 0], [1, 1, 0], [0, 1, 0]], dtype=bool)
    assert spans_top_to_bottom(grid)


def test_disconnected_rows_do_not_span():
    grid = np.array([[1, 0, 0], [0, 0, 0], [0, 1, 0]], dtype=bool)
    assert not spans_top_to_bottom(grid)


def test_single_cell_lattice():
    assert spans_top_to_bottom(np.array([[True]]))


def test_reproducible_seed():
    a = run_trials(size=12, probability=0.4, trials=20, seed=7)
    b = run_trials(size=12, probability=0.4, trials=20, seed=7)
    assert a == b


@pytest.mark.parametrize("kwargs", [
    {"size": 0, "probability": 0.5, "trials": 1, "seed": 1},
    {"size": 4, "probability": 1.1, "trials": 1, "seed": 1},
    {"size": 4, "probability": 0.5, "trials": 0, "seed": 1},
])
def test_invalid_inputs(kwargs):
    with pytest.raises(ValueError):
        run_trials(**kwargs)
