from numb3rs import validate


def main():
    test_true()
    test_false()

def test_true():
    assert validate("127.0.0.1") == True
    assert validate("255.67.90.186") == True
    assert validate("255.255.255.255") == True

def test_false():
    assert validate("501.600.0.1") == False
    assert validate("0.20.256.256") == False
    assert validate("89.67.1000.186") == False
    assert validate("255.255.255.5550") == False
    assert validate("cat") == False

if __name__ == "__main__":
    main()
