import re


def main():
    print(parse(input("HTML: ")))


def parse(s):
    match = re.search(r'.+src="https?://(?:www\.)?youtube\.com/embed/(\w+?)"', s)
    if match:
        link = f"https://youtu.be/{match.group(1)}"
        return link
    else:
        return None


if __name__ == "__main__":
    main()