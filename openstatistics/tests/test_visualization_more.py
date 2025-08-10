import sys

import types


def test_histogram_stubbed_matplotlib(monkeypatch):
    import openstatistics.visualization.plots as plots

    class DummyAx:
        def hist(self, *args, **kwargs):
            return []

        def set_title(self, *args, **kwargs):
            pass

        def set_xlabel(self, *args, **kwargs):
            pass

        def set_ylabel(self, *args, **kwargs):
            pass

    class DummyFig:
        pass

    class DummyPlt:
        def subplots(self):
            return DummyFig(), DummyAx()

    mod = types.SimpleNamespace(pyplot=DummyPlt())
    sys.modules["matplotlib"] = mod  # type: ignore[assignment]
    sys.modules["matplotlib.pyplot"] = mod.pyplot  # type: ignore[assignment]

    fig, ax = plots.histogram([1, 2, 3], bins=2, title="t")
    assert fig is not None and ax is not None

    # Call again without title to cover false branch
    fig2, ax2 = plots.histogram([2, 3, 4], bins=2)
    assert fig2 is not None and ax2 is not None


