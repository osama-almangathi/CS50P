from bank import value


def test_hello_upper():
    assert value("Hello!") == 0
    assert value("Hello, osama!") == 0

def test_hello_lower():
    assert value("hello there!") == 0
    assert value("hello, osama") == 0

def test_startwith_h_upper():
    assert value("Hiiii there!") == 20
    assert value("How are you buddy?") == 20

def test_sartwith_h_lower():
    assert value("hi there!") == 20
    assert value("highly hi dude!") == 20

def test_other_upper():
    assert value("What's up?") == 100
    assert value("What's happening?") == 100

def test_other_lower():
    assert value("what is he reading?") == 100
    assert value("my maaaan!") == 100

def test_nums():
    assert value("0") == 100
    assert value("79") == 100
    assert value("-54") == 100

