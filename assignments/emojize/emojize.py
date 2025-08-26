import emoji


def main():
    codes = input("Input: ")
    emojized = emoji.emojize(codes, language="alias")
    print(emojized)

main()