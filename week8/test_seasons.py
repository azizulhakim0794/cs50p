import pytest
from seasons import get_datetime

def test_get_time():
    assert get_datetime("1970-01-01") == ["1970", "01", "01"]

def test_value_error():
    with pytest.raises(ValueError):
        get_datetime("January 1, 1999")