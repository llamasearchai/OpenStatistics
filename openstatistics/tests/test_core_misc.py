import pytest

from openstatistics.core.exceptions import InvalidInputError
from openstatistics.core.statistics import correlation


def test_correlation_zero_stddev_raises():
    with pytest.raises(InvalidInputError):
        correlation([1, 1, 1], [1, 2, 3])


