import re


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    pattern = re.search(r"^([0-9]{1,3})\.([0-9]{1,3})\.([0-9]{1,3})\.([0-9]{1,3})$", ip)
    if pattern:
        for i in range(1, 5):
            if int(pattern.group(i)) > 255:
                return False
        return True
    else:
        return False

if __name__ == "__main__":
    main()