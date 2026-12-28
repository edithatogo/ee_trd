"""Regression tests for installed modules and the two PSA data interfaces."""

from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from trd_cea.core.deltas import compute_deltas
from trd_cea.core.io import PSAData
from trd_cea.core.nmb import compute_nmb
from trd_cea.core.validation import validate_psa_parameters
from trd_cea.models.io import save_results
from trd_cea.plotting.publication import FigureArtifacts, _get_cmap


def test_psa_validation() -> None:
    """Inspect numeric column types before checking for negative values."""
    frame = pd.DataFrame(
        {"strategy": ["A"], "draw": [1], "cost": [3.0], "effect": [1.5]}
    )
    assert validate_psa_parameters(frame) == (True, [])
    for column in ("cost", "effect"):
        changed = frame.assign(**{column: ["invalid"]})
        valid, errors = validate_psa_parameters(changed)
        assert not valid
        expected = f"{column.title()} column must contain numeric values"
        assert errors == [expected]


def test_core_deltas_read_mapping() -> None:
    """Respect the base strategy stored in the core configuration mapping."""
    frame = pd.DataFrame(
        {
            "strategy": ["A", "B"],
            "draw": [1, 1],
            "cost": [3, 8],
            "effect": [1, 3],
        }
    )
    result = compute_deltas(PSAData(frame, {"base": "A"}, 1), "B")
    assert result.base_strategy == "A"
    assert result.df.to_dict("records") == [{"draw": 1, "dE": 2, "dC": 5}]


def test_vector_nmb_matches_scalar() -> None:
    """Array and scalar inputs must use the same arithmetic."""
    costs = np.array([2.0, 4.0])
    effects = np.array([1.0, 0.0])
    values = compute_nmb(costs, effects, 5.0)
    assert values.tolist() == [compute_nmb(2.0, 1.0, 5.0), -4.0]


def test_string_path_round_trip(tmp_path: Path) -> None:
    """Allow model callers to pass a string pointing into a new directory."""
    frame = pd.DataFrame({"value": [42]})
    target = tmp_path / "reports" / "data.csv"
    save_results(frame, str(target))
    pd.testing.assert_frame_equal(frame, pd.read_csv(target))


def test_plot_imports() -> None:
    """Load the installed plotting helpers and registry without a GUI."""
    from typing import get_type_hints

    from trd_cea.plotting import bia_plots, vbp_plots

    assert _get_cmap("tab10").name == "tab10"
    with pytest.raises(KeyError):
        _get_cmap("unknown-colormap")
    hints = get_type_hints(vbp_plots.plot_vbp_curve)
    assert hints["return"] is FigureArtifacts
    assert bia_plots.FigureArtifacts is FigureArtifacts
