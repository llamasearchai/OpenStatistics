from openstatistics.utils.helpers import chunked
from openstatistics.utils.database import InMemoryDB
from openstatistics.utils.config import load_settings
from openstatistics.utils.logging import configure_logging


def test_helpers_and_config_and_db():
    assert chunked([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    # Also ensure exact fit branch is covered
    assert chunked([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]
    db = InMemoryDB()
    db.set("k", 1)
    assert db.get("k") == 1
    db.delete("k")
    assert db.get("k") is None
    s = load_settings()
    assert hasattr(s, "debug")
    configure_logging()


