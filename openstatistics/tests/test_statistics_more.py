import pytest

from openstatistics.core.statistics import correlation, covariance


def test_covariance_mismatched_lengths():
    with pytest.raises(Exception):
        covariance([1, 2], [1])


def test_correlation_mismatched_lengths():
    with pytest.raises(Exception):
        correlation([1, 2], [1])


