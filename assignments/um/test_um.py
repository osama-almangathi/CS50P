from um import count


def main():
    test_1()
    test_2()
    test_3()

def test_1():
    assert count("um") == 1
    assert count("um?") == 1
    assert count("um... but um..., um, okay") == 3


def test_2():
    assert count("Um, thanks for the album.") == 1
    assert count("Um, thanks, um...") == 2


def test_3():
    assert count("that food is so yummy yummy") == 0
    assert count("your mummy is beumtiful") == 0


if __name__ == "__main__":
    main()