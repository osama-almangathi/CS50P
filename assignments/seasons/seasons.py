from datetime import date
import inflect
import sys


p = inflect.engine()

def main():
    try:
        year, month, day = input("Date of Birth: ").strip().split("-")
    except ValueError:
        sys.exit("Invalid Date")

    print(numerals_to_words(year, month, day))

def numerals_to_words(year, month, day):
    try:
        user_birthdate = date(int(year), int(month), int(day))
    except ValueError:
        return "Invalid Date"

    current_date = date.today()
    difference = current_date - user_birthdate
    numerals = int(difference.total_seconds() / 60)
    words = f"{p.number_to_words(numerals, andword='')} minutes"
    return words.capitalize()


if __name__ == "__main__":
    main()