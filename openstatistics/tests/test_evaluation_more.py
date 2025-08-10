import pytest

from openstatistics.core.evaluation import mean_squared_error, precision_recall_f1


def test_precision_recall_f1_mismatched_lengths():
    with pytest.raises(Exception):
        precision_recall_f1([1, 0], [1])


def test_mse_mismatched_lengths():
    with pytest.raises(Exception):
        mean_squared_error([1.0], [1.0, 2.0])


