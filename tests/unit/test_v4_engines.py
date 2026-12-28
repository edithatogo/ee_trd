"""Regression coverage for the packaged V4 engines and their callers."""

import pandas as pd
import pytest

from trd_cea.models import v4_bia, v4_cea
from trd_cea.models.io import PSAData, StrategyConfig


@pytest.fixture
def draws() -> PSAData:
    """Build paired draws with different break-even values."""
    table = pd.DataFrame(
        [(1, "A", 10, 1), (1, "B", 30, 2), (2, "A", 20, 1), (2, "B", 40, 3)],
        columns=["draw", "strategy", "cost", "effect"],
    )
    table["perspective"] = "health_system"
    config = StrategyConfig(
        "A",
        ["health_system"],
        ["A", "B"],
        {},
        "QALY",
        "AUD",
    )
    return PSAData(table, config, "health_system", "AU")


def test_v4_cost_and_effect_columns(draws: PSAData) -> None:
    """Use mean costs and effects for the deterministic calculation."""
    result = v4_cea.run_deterministic_cea(draws, lambda_threshold=15)
    values = result.deterministic.set_index("strategy")
    assert values["cost"].to_dict() == {"A": 15, "B": 35}
    assert values["nmb"].to_dict() == {"A": 0, "B": 2.5}


def test_draw_level_choices_change_with_threshold(draws: PSAData) -> None:
    """Check probabilities on both sides of each decision point."""
    grid = v4_cea.build_lambda_grid(0, 30, 15)
    frame = v4_cea.compute_ceac(draws, grid).ceac
    b = frame.loc[frame["strategy"] == "B"]
    assert b["probability_optimal"].tolist() == [0, 0.5, 1]
    assert len(v4_cea.compute_ceaf(draws, grid).ceaf) == 3
    assert len(v4_cea.compute_inmb_distributions(draws, 15)) == 2


def test_budget_accumulates_within_strategy(draws: PSAData) -> None:
    """Ensure different strategies do not share running totals."""
    annual = v4_bia.calculate_annual_budget_impact(draws, 2, 10)
    cumulative = v4_bia.calculate_cumulative_budget_impact(annual)
    for _, group in cumulative.groupby("strategy"):
        totals = group["annual_cost"].cumsum()
        pd.testing.assert_series_equal(
            group["cumulative_cost"], totals, check_names=False
        )


def test_explicit_budget_shares_are_preserved(draws: PSAData) -> None:
    """Account for strategies introduced after the first year."""
    initial = {"A": 1.0}
    final = {"B": 1.0}
    result = v4_bia.calculate_budget_impact(draws, 10, 2, initial, final)
    frame = result.market_share_evolution
    b = frame.loc[frame["strategy"] == "B"]
    assert b["market_share"].tolist() == [0, 0.5, 1]
    assert frame.groupby("year")["market_share"].sum().eq(1).all()
    assert not result.annual_budget_impact.empty
    assert not result.cumulative_budget_impact.empty
