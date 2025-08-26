def main():
    result = get_per("Fraction: ")
    print(result)


def get_per(prompt):
    while True:
        num = input(prompt)
        index = num.find("/")
        try:
            x = int(num[:index])
            y = int(num[index + 1:])
            fraction = round((x / y), 2)
            if x > y:
                continue
            break
        except (ValueError, ZeroDivisionError):
            pass
    percentage = int(fraction * 100)
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return str(percentage) + "%"

main()