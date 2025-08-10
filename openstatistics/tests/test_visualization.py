import pytest

from openstatistics.visualization.dashboards import text_summary
from openstatistics.visualization.interactive import bin_values
from openstatistics.visualization.plots import histogram


def test_text_summary_and_binning():
    summary = text_summary({"b": 2.0, "a": 1.0})
    assert "a: 1.000000" in summary and "b: 2.000000" in summary
    counts = bin_values([0, 1, 2, 3, 4, 5], bins=3)
    assert sum(counts) == 6 and len(counts) == 3


def test_histogram_requires_matplotlib(monkeypatch):
    # Simulate matplotlib absence by removing module
    import sys

    sys.modules.pop("matplotlib", None)
    sys.modules.pop("matplotlib.pyplot", None)
    with pytest.raises(Exception):  # DependencyUnavailableError
        histogram([1, 2, 3])


