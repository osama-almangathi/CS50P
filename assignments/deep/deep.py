'''
Problem Set 1: Deep Thought
1- Asking the user and getting his answer.
2- Checking whether the user's answer is correct or not
3- Outputting Yes or No based on user's answer
'''

def main():
    # Ask the user
    user_answer = input("What is the Answer to the Great Question of Life, the Universe, and Everything? ").lower().strip()
    # Check the user's answer
    if user_answer == "42" or user_answer == "forty-two" or user_answer == "forty two":
        # print the result
        print("Yes")
    else:
        print("No")

main()