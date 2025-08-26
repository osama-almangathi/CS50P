


def main():
    twttr = input("Input: ")
    print(f"Output: {shorten(twttr)}")

def shorten(txt):
    vowels = ["a", "e", "i", "o", "u"]
    for letter in txt:
        if letter.lower() in vowels:
            txt = txt.replace(letter, "")
    return txt


if __name__ == "__main__":
    main()
