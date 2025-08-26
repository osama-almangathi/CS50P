from plates import is_valid


def test_start_with_letters():
    assert is_valid("AA3") == True
    assert is_valid("345A") == False
    assert is_valid("987") == False

def test_less_than_six():
    assert is_valid("ASTYF") == True
    assert is_valid("GERMAN") == True
    assert is_valid("HELLO") == True
    assert is_valid("GOODBUY") == False

def test_no_punctuation_marks():
    assert is_valid("HELLO.") == False
    assert is_valid("WHAT'S") == False
    assert is_valid("&%$*)") == False
    assert is_valid("AAAAA") == True

def test_mid_num():
    assert is_valid("CS50") == True
    assert is_valid("AA7T7") == False

def test_end_num_first_not_zero():
    assert is_valid("CS05") == False
    assert is_valid("AAG70") == True