import json
import sys
import types

from openstatistics.cli.main import main
from openstatistics.integrations import llm as llm_integration


def test_cli_llm_with_stub(capsys, monkeypatch):
    class Model:
        def prompt(self, prompt):
            return types.SimpleNamespace(text=f"ok:{prompt}")

    class LLM:
        @staticmethod
        def get_model(name=None):  # pragma: no cover
            return Model()

        @staticmethod
        def get_default_model():
            return Model()

    sys.modules["llm"] = LLM

    code = main(["llm", "ping"])  # type: ignore[arg-type]
    assert code == 0
    out = capsys.readouterr().out.strip()
    data = json.loads(out)
    assert data["text"].startswith("ok:")


def test_cli_llm_error_path(capsys, monkeypatch):
    def raise_err(prompt, model=None):
        raise RuntimeError("boom")

    monkeypatch.setattr(llm_integration, "llm_complete", raise_err)
    code = main(["llm", "ping"])  # type: ignore[arg-type]
    assert code == 1
    out = capsys.readouterr().out.strip()
    data = json.loads(out)
    assert "error" in data


def test_cli_llm_named_model_stub(capsys, monkeypatch):
    # Cover the path where a specific model name is supplied
    class Model:
        def prompt(self, prompt):
            return types.SimpleNamespace(text=f"ok:{prompt}")

    class LLM:
        @staticmethod
        def get_model(name=None):  # pragma: no cover
            return Model()

        @staticmethod
        def get_default_model():
            return Model()

    sys.modules["llm"] = LLM

    code = main(["llm", "pong", "--model", "dummy"])  # type: ignore[arg-type]
    assert code == 0
    out = capsys.readouterr().out.strip()
    data = json.loads(out)
    assert data["text"].startswith("ok:")

