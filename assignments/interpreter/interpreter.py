'''
Problem Set 1: Math Interpreter
1- Prompting the user for an arithmetic expression
2- Calculates
3- Outputting the result as a floating point
'''

def main():
    # Prompting the user
    expression = input("Expression: ").strip()
    # Calculating & outputting
    x, y, z = expression.split(" ")
    x = float(x)
    z = float(z)
    if y == "+":
        print(x + z)
    elif y == "-":
        print(x - z)
    elif y == "*":
        print(x * z)
    elif y == "/":
        print(x / z)

main()