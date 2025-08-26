'''
Problem Set 1: Home Federal Savings Bank
1- Prompting the user for greeting.
2- Checking whether the user's greeting starts with hello.
3- Checking whether the user's greeting starts with an h but not hello.
4- Outputting the result based on the user greeting
'''

def main():
    # Prompting the user
    user_input = input("Greeting: ").lower().strip()
    # checking the user input
    if user_input.startswith("hello"):
        print("$0")
    elif user_input.startswith("h") and not user_input.startswith("hello"):
        print("$20")
    else:
        print("$100")

main()