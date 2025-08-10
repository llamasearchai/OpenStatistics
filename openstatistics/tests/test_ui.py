from openstatistics.ui.components import card


def test_card():
    out = card("Title", "Body")
    assert "Title" in out and "Body" in out


