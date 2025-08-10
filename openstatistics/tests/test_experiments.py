from openstatistics.core.experiment import ab_test_summary, proportion_lift


def test_ab_test_summary_and_proportion_lift():
    a = [1, 2, 3, 4]
    b = [2, 3, 4, 5]
    s = ab_test_summary(a, b)
    assert s.metric_a == 2.5
    assert s.metric_b == 3.5
    assert s.diff == 1.0

    ra, rb, za, zb = proportion_lift(50, 100, 60, 100)
    assert ra == 0.5 and rb == 0.6
    assert isinstance(za, float) and isinstance(zb, float)


