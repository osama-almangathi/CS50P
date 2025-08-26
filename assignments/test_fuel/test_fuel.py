import pytest
from fuel import convert, gauge


def test_convert():
    assert convert("3/4") == 75
    assert convert("2/4") == 50
    assert convert("6/9") == 67

def test_gauge():
    assert gauge(99) == "F"
    assert gauge(99.5) == "F"
    assert gauge(100) == "F"
    assert gauge(50) == "50%"
    assert gauge(67) == "67%"
    assert gauge(1) == "E"
    assert gauge(0.5) == "E"

def test_zero_division():
    with pytest.raises(ZeroDivisionError):
        convert("9/0") or convert("0/0")

def test_value_error():
    with pytest.raises(ValueError):
        convert("cat/dog") or convert("cat/5") or convert("7/dog") or convert("9/5") or convert("100/99")