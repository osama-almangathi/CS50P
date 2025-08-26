def main():
    # Prompting the user
    user_input = str(input("Greeting: ")).strip()
    print(value(user_input))

def value(greeting):
    greeting = greeting.lower()
      # checking the user input
    if greeting.startswith("hello"):
        return 0
    elif greeting.startswith("h") and not greeting.startswith("hello"):
        return 20
    else:
        return 100


if __name__ == "__main__":
    main()