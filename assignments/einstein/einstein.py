'''
Problem Set 0: Einstein
1- Prompting the user for input
2- converting the mass the equivalent number of Joules
3- Printing the result
'''

# Getting the user input
def main():
    user_mass = int(input("m: "))
    result_joules = user_mass * 90000000000000000
    print(result_joules)

# Calling the main function
main()