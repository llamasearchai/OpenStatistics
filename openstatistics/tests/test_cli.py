import json

from openstatistics.cli.main import main


def test_cli_mean(capsys):
    code = main(["mean", "1,2,3"])  # type: ignore[arg-type]
    assert code == 0
    out = capsys.readouterr().out.strip()
    data = json.loads(out)
    assert data["mean"] == 2.0


def test_cli_ttest_and_accuracy(capsys):
    code = main(["ttest", "1,2,3", "2,3,4"])  # type: ignore[arg-type]
    assert code == 0
    out = capsys.readouterr().out.strip()
    data = json.loads(out)
    assert set(data.keys()) == {"t", "df"}

    code = main(["accuracy", "1,0,1", "1,1,1"])  # type: ignore[arg-type]
    assert code == 0
    out = capsys.readouterr().out.strip()
    data = json.loads(out)
    assert 0.0 <= data["accuracy"] <= 1.0


