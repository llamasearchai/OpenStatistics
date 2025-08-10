import math

import pytest

from openstatistics.core.statistics import (
    correlation,
    covariance,
    mean,
    proportion_ztest,
    stddev,
    two_sample_ttest,
    variance,
)
from openstatistics.core.exceptions import InvalidInputError, NotEnoughDataError


def test_mean_variance_stddev():
    data = [1, 2, 3, 4]
    assert mean(data) == 2.5
    assert pytest.approx(variance(data, ddof=1), rel=1e-12) == 1.6666666666666667
    assert pytest.approx(stddev(data, ddof=1), rel=1e-12) == math.sqrt(1.6666666666666667)


def test_covariance_correlation():
    x = [1, 2, 3]
    y = [1, 2, 3]
    assert pytest.approx(covariance(x, y, ddof=1), rel=1e-12) == 1.0
    assert pytest.approx(correlation(x, y), rel=1e-12) == 1.0


def test_two_sample_ttest_and_errors():
    a = [1, 2, 3, 4, 5]
    b = [2, 3, 4, 5, 6]
    t, df = two_sample_ttest(a, b, equal_var=False)
    assert isinstance(t, float) and isinstance(df, float)
    with pytest.raises(NotEnoughDataError):
        two_sample_ttest([1], [2])


def test_proportion_ztest():
    z, se = proportion_ztest(50, 100, 0.5)
    assert isinstance(z, float) and isinstance(se, float)
    with pytest.raises(InvalidInputError):
        proportion_ztest(-1, 10, 0.5)
    with pytest.raises(InvalidInputError):
        proportion_ztest(1, 0, 0.5)
    with pytest.raises(InvalidInputError):
        proportion_ztest(1, 10, 0.0)


