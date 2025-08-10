from openstatistics.visualization.reporting import ab_report


def test_ab_report():
    rep = ab_report([1, 2, 3], [2, 3, 4])
    assert rep["metric_a"] == 2.0
    assert rep["metric_b"] == 3.0
    assert rep["lift"] == 1.0


