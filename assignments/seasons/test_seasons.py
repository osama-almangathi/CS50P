from seasons import numerals_to_words


def main():
    test_valid()
    test_invalid()

def test_valid():
    assert numerals_to_words(1999, 0o1, 0o1) == "Twelve million, nine hundred ninety-six thousand minutes"
    assert numerals_to_words(2003, 0o7, 0o5) == "Ten million, six hundred twenty-five thousand, seven hundred sixty minutes"

def test_invalid():
    assert numerals_to_words(7, 5, 2003) == "Invalid Date"
    assert numerals_to_words(2003, 15,20) == "Invalid Date"