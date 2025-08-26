'''
Problem Set 0: Tip
1- Prompting the user for input
2- Removing the dollar sign
3- Removing the percentage sign
4- Printing the result
'''

def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")

# Removing the dollar sign
def dollars_to_float(d):
    # TODO
    return float(d.removeprefix("$"))

# Removing the percentage sign
def percent_to_float(p):
    # TODO
    return float(p.removesuffix("%")) / 100


main()

'''
# Another Solution
def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")

# Removing the dollar sign
def dollars_to_float(d):
    # TODO
    return float(d[1:])

# Removing the percentage sign
def percent_to_float(p):
    # TODO
    return float(d[:-1]) / 100


main()
'''