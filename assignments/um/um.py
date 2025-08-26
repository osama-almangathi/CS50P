import re


def main():
    print(count(input("Text: ")))


def count(s):
    count = re.findall(r"\b(um)\b", s, re.IGNORECASE)
    if count:
        return len(count)
    else:
        return 0

if __name__ == "__main__":
    main()