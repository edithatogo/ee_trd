"""Check the wheel built from the sdist by python -m build."""

import configparser
from email.parser import Parser
from pathlib import Path
import unittest
from zipfile import ZipFile


class DistributionContractTests(unittest.TestCase):
    """Validate package discovery, syntax and public build metadata."""

    wheel: Path

    @classmethod
    def setUpClass(cls) -> None:
        """Select the actual built artifact, refusing ambiguous output."""
        wheels = sorted(Path("dist").glob("trd_cea_toolkit-*.whl"))
        if len(wheels) != 1:
            raise AssertionError(f"Expected one built wheel, found {len(wheels)}")
        cls.wheel = wheels[0]

    def test_package_sources_are_included(self) -> None:
        """A successful build must contain the public package modules."""
        with ZipFile(self.wheel) as wheel:
            names = set(wheel.namelist())
        for name in (
            "trd_cea/__init__.py",
            "trd_cea/cli.py",
            "trd_cea/core/__init__.py",
            "trd_cea/core/deltas.py",
            "trd_cea/core/documentation.py",
            "trd_cea/models/documentation.py",
        ):
            with self.subTest(name=name):
                self.assertIn(name, names)

    def test_wheel_sources_compile_on_build_interpreter(self) -> None:
        """Compile every packaged module on the CI build interpreter."""
        with ZipFile(self.wheel) as wheel:
            sources = [name for name in wheel.namelist() if name.endswith(".py")]
            self.assertTrue(sources, "The distribution must contain Python code")
            for name in sources:
                with self.subTest(name=name):
                    compile(wheel.read(name), name, "exec")

    def test_runtime_metadata_excludes_development_tools(self) -> None:
        """Installing the library must not install CI's development tools."""
        with ZipFile(self.wheel) as wheel:
            metadata_name = next(
                name
                for name in wheel.namelist()
                if name.endswith(".dist-info/METADATA")
            )
            metadata = Parser().parsestr(wheel.read(metadata_name).decode("utf-8"))
        runtime = [
            value
            for value in metadata.get_all("Requires-Dist", [])
            if "extra ==" not in value
        ]
        self.assertTrue(any(value.startswith("pandas") for value in runtime))
        for tool in ("black", "bandit", "flake8", "pytest", "safety", "pre-commit"):
            with self.subTest(tool=tool):
                self.assertFalse(any(value.startswith(tool) for value in runtime))
        self.assertEqual(metadata["Requires-Python"], ">=3.10")

    def test_cli_aliases_are_preserved(self) -> None:
        """Both existing command names must resolve to the public CLI."""
        with ZipFile(self.wheel) as wheel:
            entry_name = next(
                name
                for name in wheel.namelist()
                if name.endswith(".dist-info/entry_points.txt")
            )
            config = configparser.ConfigParser()
            config.read_string(wheel.read(entry_name).decode("utf-8"))
        for command in ("trd-cea", "trd-cea-analyze"):
            with self.subTest(command=command):
                self.assertEqual(config["console_scripts"][command], "trd_cea.cli:main")
