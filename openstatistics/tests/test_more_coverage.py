import pytest

from openstatistics.core.evaluation import precision_recall_f1
from openstatistics.core.statistics import proportion_ztest
from openstatistics.experiments.multivariate import average_lift_by_variant


def test_precision_recall_edge_cases():
    # No positives in predictions -> precision 0
    p, r, f1 = precision_recall_f1([1, 1, 0], [0, 0, 0])
    assert p == 0.0 and r == 0.0 and f1 == 0.0


def test_ztest_invalid_inputs():
    with pytest.raises(Exception):
        proportion_ztest(1, 10, 1.1)


def test_multivariate_invalid_inputs():
    with pytest.raises(Exception):
        average_lift_by_variant([], {"X": [1]})
    with pytest.raises(Exception):
        average_lift_by_variant([1], {"X": []})


