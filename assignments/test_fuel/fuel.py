def main():
    result = gauge(convert(input("Fraction: ")))
    print(result)

def convert(fraction):
    while True:
        num = fraction
        index = num.find("/")
        x = int(num[:index])
        y = int(num[index + 1:])
        if x > y and y != 0:
            raise ValueError
        percentage = round((x / y) * 100)
        return percentage

def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return str(percentage) + "%"

if __name__ == "__main__":
    main()