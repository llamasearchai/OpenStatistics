import pytest

from openstatistics.experiments.ab_testing import compare
from openstatistics.experiments.design import sample_size_for_mean, sample_size_for_proportion
from openstatistics.experiments.multivariate import average_lift_by_variant
from openstatistics.experiments.sequential import pocock_boundary, z_stat_from_proportions


def test_experiment_high_level_helpers():
    res = compare([1, 2, 3], [2, 3, 4])
    assert res.lift == 1.0

    n = sample_size_for_mean(delta=0.5, stddev=1.0, alpha=0.05, power=0.8)
    assert isinstance(n, int) and n >= 2

    np = sample_size_for_proportion(p=0.2, delta=0.05, alpha=0.05, power=0.8)
    assert isinstance(np, int) and np >= 2

    lifts = average_lift_by_variant([1, 2, 3], {"X": [2, 3, 4]})
    assert pytest.approx(lifts["X"]) == 1.0

    zb = pocock_boundary(total_looks=3)
    assert zb > 0
    z = z_stat_from_proportions(50, 100, 0.5)
    assert isinstance(z, float)


