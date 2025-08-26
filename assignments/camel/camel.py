'''
Problem Set 1: Meal Time
1- Prompting the user
2- Converting to the snake_case
3- Outputting the result
'''

def main():
    user_input = input("camelCase: ")
    for letter in user_input:
        if letter.isupper():
            converted = "_" + letter.lower()
            user_input = user_input.replace(letter, converted)
    print(f"snake_case: {user_input}")
main()


'''
Another solution
def main():
    user_input = input("camelCase: ")
    print("snake_case: ", end="")
    for letter in user_input:
        if letter.islower():
            print(letter, end="")
        else:
            print("_", letter.lower(), sep="", end="")
    print()
main()
'''