"""Exercise the return values and exports used by installed analysis code."""

from pathlib import Path

import matplotlib as mpl
import pandas as pd
import pytest

from trd_cea.analysis import run_analysis_pipeline
from trd_cea.core.reconcile_v1_v2 import compare_figures, write_summary
from trd_cea.models.time_to_benefit_engine import (
    TimeToBenefitResult,
    perform_time_to_benefit_sensitivity_analysis,
)
from trd_cea.plotting.publication_style import apply_publication_style


def test_compare_figure_sizes(tmp_path: Path) -> None:
    """Keep one-sided entries and report the absolute size delta."""
    left, right = tmp_path / "one", tmp_path / "two"
    left.write_bytes(b"")
    right.write_bytes(b"abc")
    result = compare_figures({"both": left, "old": right}, {"both": right})
    assert result["both"]["size_diff"] == 3
    assert "warning" in result["old"]


def test_summary_returns_status(tmp_path: Path) -> None:
    """Surface CSV comparison errors to the command exit status."""
    assert write_summary(tmp_path, {}, {}, 0.1) is True
    errors = {"failed": {"error": "Missing input"}}
    assert write_summary(tmp_path, errors, {}, 0.1) is False


def test_validate_mapping_and_file(tmp_path: Path) -> None:
    """Check a mapping and YAML path before running an analysis."""
    path = tmp_path / "empty.yml"
    path.write_text("{}", encoding="utf-8")
    with pytest.raises(ValueError, match="strategies"):
        run_analysis_pipeline(path)
    with pytest.raises(ValueError, match="strategies"):
        run_analysis_pipeline({})
    cfg = {"strategies": {"A": {}}, "time_horizon": 5, "wtp_threshold": 50000}
    with pytest.raises(NotImplementedError, match="cea"):
        run_analysis_pipeline(cfg, analysis_type="cea")
    with pytest.raises(ValueError, match="Unknown analysis type"):
        run_analysis_pipeline(cfg, analysis_type="unknown")


def test_return_sensitivity_rows() -> None:
    """Preserve one result per simulated strategy."""
    days = pd.DataFrame({"strategy": ["A", "B"]})
    empty = pd.DataFrame()
    base = TimeToBenefitResult(
        days,
        empty,
        empty,
        empty,
        empty,
        "health_system",
        None,
    )
    result = perform_time_to_benefit_sensitivity_analysis(base, n_scenarios=2)
    assert result["strategy"].tolist() == ["A", "B"]


def test_plot_configuration() -> None:
    """Apply the configured style without leaking global test state."""
    with mpl.rc_context():
        apply_publication_style()
        assert mpl.rcParams["figure.dpi"] == 300


def test_threshold_export_uses_curve_rows(tmp_path: Path) -> None:
    """Use the prices and probabilities already returned by the V4 curve."""
    from trd_cea.analysis.generate_missing_v4_data import generate_vbp_data
    from trd_cea.models.io import PSAData, StrategyConfig

    data = pd.DataFrame(
        [(1, "UC", 10, 1), (1, "ECT", 20, 2)],
        columns=["draw", "strategy", "cost", "effect"],
    )
    config = StrategyConfig(
        "UC",
        ["healthcare"],
        ["UC", "ECT"],
        {},
        "QALY",
        "AUD",
    )
    generate_vbp_data(PSAData(data, config, "healthcare", "AU"), tmp_path)
    curve = pd.read_csv(tmp_path / "vbp_curves.csv")
    thresholds = pd.read_csv(tmp_path / "threshold_prices.csv")
    assert thresholds["wtp"].tolist() == [25000, 50000, 75000, 100000]
    selected = curve[curve["wtp"].isin(thresholds["wtp"])]
    pd.testing.assert_frame_equal(thresholds, selected.reset_index(drop=True))
