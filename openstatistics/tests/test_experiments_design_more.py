import pytest

from openstatistics.experiments.design import sample_size_for_mean


def test_sample_size_for_mean_invalid_alpha_power():
    with pytest.raises(Exception):
        sample_size_for_mean(delta=1.0, stddev=1.0, alpha=0.0)
    with pytest.raises(Exception):
        sample_size_for_mean(delta=1.0, stddev=1.0, power=0.0)


