import pytest
from working import convert


def main():
    test_1()
    test_2()
    test_3()


def test_1():
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("3 AM to 9 PM") == "03:00 to 21:00"
    assert convert("2 PM to 9 AM") == "14:00 to 09:00"
    assert convert("12 PM to 12 AM") == "12:00 to 00:00"


def test_2():
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("3:30 AM to 9:45 PM") == "03:30 to 21:45"
    assert convert("2:55 PM to 9:01 AM") == "14:55 to 09:01"
    assert convert("12:09 PM to 12:15 AM") == "12:09 to 00:15"


def test_3():
    with pytest.raises(ValueError):
        assert convert("9:60 AM to 5:60 PM")
    with pytest.raises(ValueError):
        assert convert("9 AM - 5 PM")
    with pytest.raises(ValueError):
        assert convert("9AM to 5PM")
    with pytest.raises(ValueError):
        assert convert("09:00 AM - 17:00 PM")
    with pytest.raises(ValueError):
        assert convert("09:00 AM to 17:00")

if __name__ == "__main__":
    main()