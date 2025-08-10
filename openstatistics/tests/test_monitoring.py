from openstatistics.monitoring.metrics import RollingAverage
from openstatistics.monitoring.alerts import ThresholdAlert
from openstatistics.monitoring.health import ping
from openstatistics.monitoring.tracking import Tracker


def test_monitoring_components():
    ra = RollingAverage(window=3)
    ra.add(1)
    ra.add(2)
    ra.add(3)
    assert ra.value() == 2.0

    alert = ThresholdAlert(2.5, direction="above")
    assert alert.triggered(3.0) is True
    assert alert.triggered(2.0) is False

    assert ping() == "ok"

    tr = Tracker()
    tr.log("a", 1)
    tr.log("a", 2)
    tr.log("b", 3)
    sums = tr.sums()
    assert sums["a"] == 3.0 and sums["b"] == 3.0


