'''
Problem Set 0: Making Faces
1- Creating the convert function
2- Creating a main function and getting the user's input
3- converting user's emoticons to emoji
4- Printing the result
'''

# Conver Function
def conver(user_input):
    return user_input.replace(":)", "🙂").replace(":(", "🙁")

# Main Function
def main():
    converted_input = conver(input("Please type a mesaage! "))
    print(converted_input)

# Calling the main function
main()