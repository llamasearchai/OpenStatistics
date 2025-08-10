import pytest

from openstatistics.core.exceptions import InvalidInputError, NotEnoughDataError
from openstatistics.core.evaluation import accuracy, mean_absolute_error
from openstatistics.core.experiment import ab_test_summary, proportion_lift
from openstatistics.core.statistics import covariance, mean, two_sample_ttest, variance
from openstatistics.data.processing import standardize
from openstatistics.data.validation import assert_same_length
from openstatistics.experiments.design import sample_size_for_mean, sample_size_for_proportion
from openstatistics.experiments.multivariate import average_lift_by_variant
from openstatistics.experiments.sequential import pocock_boundary, z_stat_from_proportions
from openstatistics.monitoring.alerts import ThresholdAlert
from openstatistics.monitoring.metrics import RollingAverage
from openstatistics.utils.helpers import chunked


def test_statistics_error_branches():
    with pytest.raises(NotEnoughDataError):
        mean([])
    with pytest.raises(NotEnoughDataError):
        variance([1], ddof=1)
    with pytest.raises(InvalidInputError):
        covariance([1, 2, 3], [1, 2])
    # Cover equal_var=True branch
    t, df = two_sample_ttest([1, 2, 3], [2, 3, 4], equal_var=True)
    assert isinstance(t, float) and isinstance(df, float)


def test_evaluation_error_branches():
    with pytest.raises(InvalidInputError):
        accuracy([1, 0], [1])
    with pytest.raises(InvalidInputError):
        mean_absolute_error([], [1.0])


def test_experiment_error_branches():
    with pytest.raises(InvalidInputError):
        ab_test_summary([1], [2, 3])
    with pytest.raises(InvalidInputError):
        proportion_lift(1, 0, 1, 1)
    with pytest.raises(InvalidInputError):
        proportion_lift(2, 1, -1, 1)


def test_data_processing_edges():
    assert standardize([]) == []
    assert standardize([1, 1, 1]) == [0.0, 0.0, 0.0]
    with pytest.raises(ValueError):
        chunked([1, 2, 3], 0)


def test_experiment_design_edges():
    with pytest.raises(InvalidInputError):
        sample_size_for_mean(delta=-1.0, stddev=1.0)
    with pytest.raises(InvalidInputError):
        sample_size_for_proportion(p=1.2, delta=0.1)


def test_sequential_edges():
    with pytest.raises(InvalidInputError):
        pocock_boundary(0)
    with pytest.raises(InvalidInputError):
        z_stat_from_proportions(1, 0, 0.5)
    with pytest.raises(InvalidInputError):
        z_stat_from_proportions(1, 1, 0.0)


def test_monitoring_edges():
    with pytest.raises(ValueError):
        RollingAverage(window=0)
    ra = RollingAverage(window=2)
    assert ra.value() == 0.0
    with pytest.raises(ValueError):
        ThresholdAlert(1.0, direction="sideways")


