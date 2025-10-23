import pytest

from src.pipeline import (
    ConsoleWriter,
    CSVLoader,
    FilterHighValueCustomers,
    Pipeline,
    PointsMultiplier,
)


@pytest.fixture
def loader():
    """Fixture: Returns a mock CSV loader."""
    return CSVLoader()


@pytest.fixture
def processors():
    """Fixture: Returns a list of processors for the pipeline."""
    return [FilterHighValueCustomers(), PointsMultiplier(multiplier=2)]


@pytest.fixture
def mock_writer():
    """Fixture: Returns a console writer."""
    return ConsoleWriter()


@pytest.fixture
def pipeline(loader, processors, mock_writer):
    """Fixture: Builds a complete pipeline instance."""
    return Pipeline(loader=loader, processors=processors, writer=mock_writer)


def test_pipeline_initialization(pipeline):
    """Ensure pipeline initializes with correct components."""
    assert hasattr(pipeline, "loader")
    assert hasattr(pipeline, "processors")
    assert hasattr(pipeline, "writer")
    assert len(pipeline.processors) == 2


def test_loader_returns_expected_data(loader):
    """Ensure loader returns mock dataset."""
    data = loader.load()
    assert isinstance(data, list)
    assert all("customer" in d and "points" in d for d in data)
    assert len(data) == 3


def test_filter_high_value_customers(processors):
    """Ensure filtering removes low-value customers."""
    sample = [
        {"customer": "Alice", "points": 120},
        {"customer": "Bob", "points": 90},
    ]
    filtered = processors[0].process(sample)
    assert len(filtered) == 1
    assert filtered[0]["customer"] == "Alice"


def test_points_multiplier(processors):
    """Ensure multiplier doubles point values."""
    sample = [{"customer": "Alice", "points": 100}]
    transformed = processors[1].process(sample)
    assert transformed[0]["points"] == 200


def test_pipeline_execution_output(pipeline, capfd):
    """Full integration test — run the pipeline and verify console output."""
    pipeline.run()
    out, _ = capfd.readouterr()

    # Validate expected output
    assert "Alice: 2400 points" in out
    assert "Charlie: 2200 points" in out
    assert "Bob: 1900 points" in out


def test_pipeline_output_type(pipeline, capfd):
    """Ensure pipeline output is string-based console text."""
    pipeline.run()
    out, _ = capfd.readouterr()
    assert isinstance(out, str)
    assert "points" in out
