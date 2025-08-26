import sys
import csv
from tabulate import tabulate


def main():
    menu = []

    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    elif not sys.argv[1].lower().endswith(".csv"):
        sys.exit("Not a CSV file")
    else:
        try:
            with open(sys.argv[1]) as file:
                reader = csv.DictReader(file)
                for row in reader:
                    menu.append(row)
        except FileNotFoundError:
            sys.exit("File does not exist")

        print(tabulate(menu, headers="keys", tablefmt="grid"))

main()

