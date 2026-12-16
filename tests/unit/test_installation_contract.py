"""Regressions for installation and Python 3.10 metadata helpers."""

import importlib
from pathlib import Path
import subprocess
import sys
from typing import get_type_hints

import pytest
import yaml


def test_package_imports_outside_checkout(tmp_path: Path) -> None:
    """An isolated interpreter must find the installed public package."""
    script = "import trd_cea; print(trd_cea.__file__)"
    result = subprocess.run(
        [sys.executable, "-I", "-c", script],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert "trd_cea" in result.stdout


def test_incremental_analysis_annotations_resolve() -> None:
    """Resolve the PSA data annotation for introspection and type checks."""
    from trd_cea.core.deltas import compute_incremental_analysis
    from trd_cea.core.io import PSAData

    assert get_type_hints(compute_incremental_analysis)["psa"] is PSAData


@pytest.mark.parametrize(
    "module_name",
    ["trd_cea.core.documentation", "trd_cea.models.documentation"],
)
def test_documentation_tags(module_name: str, tmp_path: Path) -> None:
    """Quoted tags remain valid YAML on every supported Python version."""
    module = importlib.import_module(module_name)
    system = module.KnowledgeManagementSystem(str(tmp_path))
    tags = ['a "quoted" tag', "back\\slash", "space and unicode μ"]
    content = system._add_metadata_header("Body", "Contract", tags, {})
    frontmatter = content.split("---", 2)[1]
    assert yaml.safe_load(frontmatter)["tags"] == tags
    assert content.endswith("Body")
