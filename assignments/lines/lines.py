import sys


def main():
    lines = 0

    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    elif not sys.argv[1].endswith(".py"):
        sys.exit("Not a python file")
    else:
        try:
            with open(sys.argv[1]) as file:
                reader = file.readlines()
                for line in reader:
                    if not line.lstrip() == "" and not line.lstrip().startswith("#"):
                        lines += 1
        except FileNotFoundError:
            sys.exit("File does not exist")

        print(lines)

main()