import pytest

from openstatistics.core.exceptions import InvalidInputError, NotEnoughDataError
from openstatistics.core.statistics import covariance, two_sample_ttest


def test_covariance_not_enough_paired_data():
    with pytest.raises(NotEnoughDataError):
        covariance([1.0], [1.0], ddof=1)


def test_two_sample_ttest_zero_denom_invalid():
    with pytest.raises(InvalidInputError):
        two_sample_ttest([1.0, 1.0], [1.0, 1.0], equal_var=False)


