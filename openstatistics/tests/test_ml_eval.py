from openstatistics.ml_evaluation.model_metrics import classification_summary, regression_summary
from openstatistics.ml_evaluation.benchmarks import benchmark_classifiers, benchmark_regressors
from openstatistics.ml_evaluation.alignment import average_refusal_rate
from openstatistics.ml_evaluation.safety_eval import toxic_rate


def test_ml_evaluation_modules():
    y_true = [1, 0, 1, 1]
    y_pred = [1, 0, 0, 1]
    cls = classification_summary(y_true, y_pred)
    assert set(cls.keys()) == {"precision", "recall", "f1"}

    reg = regression_summary([1.0, 2.0], [1.0, 2.5])
    assert set(reg.keys()) == {"mae", "mse"}

    bcls = benchmark_classifiers(y_true, {"m": y_pred})
    assert "m" in bcls

    breg = benchmark_regressors([1.0, 2.0], {"m": [1.0, 2.5]})
    assert "m" in breg

    assert average_refusal_rate([1, 0, 1], [1, 1, 0]) == 2 / 3
    assert toxic_rate([0.1, 0.6, 0.7], threshold=0.5) == 2 / 3


