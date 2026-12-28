"""Check step-care CSV numbers and repeated data validation."""

from pathlib import Path

import pytest

from trd_cea.core.data_pipeline import DataPipelineManager as CorePipeline
from trd_cea.core.utils import parse_icers
from trd_cea.models.data_pipeline import DataPipelineManager as ModelPipeline


def test_parse_icers() -> None:
    """Read old numeric rows and the dominated-strategy sentinel."""
    assert parse_icers("[]") == []
    assert parse_icers("[5, -2.5, 1e-3, inf, np.float64(2.5)]") == [
        5.0,
        -2.5,
        0.001,
        float("inf"),
        2.5,
    ]


@pytest.mark.parametrize("text", ["5", "[1,]", "[sum([1, 2])]", "[1 + 2]"])
def test_reject_non_numeric_icers(text: str) -> None:
    """Reject malformed rows and expressions."""
    with pytest.raises(ValueError):
        parse_icers(text)


@pytest.mark.parametrize("manager", [CorePipeline, ModelPipeline])
def test_revalidate_unchanged_csv(
    manager: type[CorePipeline] | type[ModelPipeline], tmp_path: Path
) -> None:
    """A different schema must be checked even if the CSV did not change."""
    source = tmp_path / "example.csv"
    source.write_text("amount\n1\n", encoding="utf-8")
    mgr = manager(str(tmp_path), str(tmp_path / "cache"))
    mgr.load_data_with_validation(source, {"required_columns": ["amount"]})
    with pytest.raises(ValueError, match="Missing required columns"):
        mgr.load_data_with_validation(source, {"required_columns": ["new"]})
