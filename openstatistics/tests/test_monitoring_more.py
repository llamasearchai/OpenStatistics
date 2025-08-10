from openstatistics.monitoring.alerts import ThresholdAlert


def test_threshold_alert_below_direction():
    alert = ThresholdAlert(2.0, direction="below")
    assert alert.triggered(1.0) is True
    assert alert.triggered(3.0) is False


