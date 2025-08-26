from twttr import shorten

# Testing uppercase
def test_upper():
    assert shorten("TWITTER") == "TWTTR"
    assert shorten("WHAT'S YOUR NAME?") == "WHT'S YR NM?"
    assert shorten("HOW ARE YOU?") == "HW R Y?"

# Testing lowercase
def test_lower():
    assert shorten("twitter") == "twttr"
    assert shorten("what's your name?") == "wht's yr nm?"
    assert shorten("how are you?") == "hw r y?"

# Testing mixedcases
def test_mixed():
    assert shorten("TwItteR") == "TwttR"
    assert shorten("whAt's yOur namE?") == "wht's yr nm?"
    assert shorten("hoW arE YoU?") == "hW r Y?"

# Testing numbers
def test_nums():
    assert shorten("12") == "12"
    assert shorten("0") == "0"
    assert shorten("-79") == "-79"