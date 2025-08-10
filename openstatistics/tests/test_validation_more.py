import pytest

from openstatistics.data.validation import assert_same_length


def test_assert_same_length_raises():
    with pytest.raises(ValueError):
        assert_same_length([1, 2, 3], [1, 2])


