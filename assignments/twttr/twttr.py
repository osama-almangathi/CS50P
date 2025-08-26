'''
Problem Set 1: Meal Time
1- Prompting the user
2- Removing the vowels
3- Outputting the result
'''


def main():
    twttr = input("Input: ")
    vowels = ["a", "A", "e", "E", "i", "I", "o", "O", "u", "U"]
    for letter in twttr:
             if letter in vowels:
                 twttr = twttr.replace(letter, "")
    print(f"Output: {twttr}")
main()


'''
def main():
    twttr = input("Input: ")
    vowels = ["a", "A", "e", "E", "i", "I", "o", "O", "u", "U"]
    print("Output: ", end="")
    for letter in twttr:
             if letter not in vowels:
                 print(letter, end="")
    print()
main()
'''