import sys
import types

import pytest

from openstatistics.integrations.sqlite_support import upsert_rows
from openstatistics.integrations.datasette_integration import create_datasette_app
from openstatistics.integrations.llm import llm_complete
from openstatistics.integrations.openai_agents import AgentRunner


def test_sqlite_utils_stub(monkeypatch):
    class Table:
        def __init__(self):
            self._rows = []

        def upsert_all(self, rows, pk="id"):
            self._rows.extend(list(rows))

        @property
        def count(self):
            return len(self._rows)

    class DB:
        def __init__(self, memory=False):
            self._tables = {}

        def __getitem__(self, key):
            self._tables.setdefault(key, Table())
            return self._tables[key]

    fake = types.SimpleNamespace(Database=DB)
    sys.modules["sqlite_utils"] = fake

    count = upsert_rows("t", [{"id": 1, "v": 2}, {"id": 2, "v": 3}], pk="id")
    assert count == 2


def test_llm_stub(monkeypatch):
    class Model:
        def prompt(self, prompt):
            return types.SimpleNamespace(text=f"ok:{prompt}")

    class LLM:
        @staticmethod
        def get_model(name=None):
            return Model()

        @staticmethod
        def get_default_model():
            return Model()

    sys.modules["llm"] = LLM
    out = llm_complete("hello")
    assert out.startswith("ok:")


def test_openai_agents_stub(monkeypatch):
    class Responses:
        @staticmethod
        def create(model, input):  # pragma: no cover
            class Content:
                def __init__(self, value):
                    self.text = types.SimpleNamespace(value=value)

            class Output:
                def __init__(self, value):
                    self.content = [Content(value)]

            return types.SimpleNamespace(output=[Output("result")])

    class Client:
        def __init__(self, api_key):
            self.responses = Responses()

    class Mod:
        OpenAI = Client

    sys.modules["openai"] = Mod
    monkeypatch.setenv("OPENAI_API_KEY", "x")

    runner = AgentRunner(model="gpt-4o-mini")
    t = runner.complete("hi")
    assert t == "result"


def test_openai_agents_stub_fallback(monkeypatch):
    class Responses:
        @staticmethod
        def create(model, input):
            class Result:
                def __str__(self):
                    return "stringified"

            # No `output` attribute to trigger fallback path
            return Result()

    class Client:
        def __init__(self, api_key):
            self.responses = Responses()

    class Mod:
        OpenAI = Client

    sys.modules["openai"] = Mod
    monkeypatch.setenv("OPENAI_API_KEY", "x")

    runner = AgentRunner(model="gpt-4o-mini")
    t = runner.complete("hi")
    assert t == "stringified"


def test_datasette_stub(monkeypatch):
    class Table:
        def __init__(self):
            self._rows = []

        def insert_all(self, rows):
            self._rows.extend(list(rows))

        def insert(self, row):
            self._rows.append(row)

        @property
        def count(self):
            return len(self._rows)

    class DB:
        def __init__(self, memory=False):
            self._tables = {}

        def __getitem__(self, key):
            self._tables.setdefault(key, Table())
            return self._tables[key]

    class DS:
        @staticmethod
        def app(dbs, metadata=None):
            return {"dbs": dbs, "metadata": metadata}

    sys.modules["sqlite_utils"] = types.SimpleNamespace(Database=DB)
    sys.modules["datasette"] = DS

    app = create_datasette_app([("a", 1.0), ("b", 2.0)])
    assert isinstance(app, dict) and "metadata" in app


