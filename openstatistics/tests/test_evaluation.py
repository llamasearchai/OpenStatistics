from openstatistics.core.evaluation import (
    accuracy,
    mean_absolute_error,
    mean_squared_error,
    precision_recall_f1,
)


def test_classification_metrics():
    y_true = [1, 0, 1, 1]
    y_pred = [1, 0, 0, 1]
    assert accuracy(y_true, y_pred) == 0.75
    p, r, f1 = precision_recall_f1(y_true, y_pred)
    assert 0.0 <= p <= 1.0
    assert 0.0 <= r <= 1.0
    assert 0.0 <= f1 <= 1.0


def test_regression_metrics():
    y_true = [1.0, 2.0, 3.0]
    y_pred = [1.0, 2.5, 2.5]
    assert mean_absolute_error(y_true, y_pred) == (0.0 + 0.5 + 0.5) / 3
    assert mean_squared_error(y_true, y_pred) == (0.0 + 0.25 + 0.25) / 3


