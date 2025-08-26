'''
Problem Set 1: Meal Time
1- Prompting the user
2- Checking whether it starts with letters
3- Checking the length of the input
4- Checking whether it contains punctuation marks
5- Checking whether it contains nums at the middle
6- Outputting the result
'''

def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    if start_with_letters(s) and less_than_six(s) and no_pm(s) and mid_num(s):
        return True
    else:
        return False

def start_with_letters(s):
        if s[0:2].isalpha():
            return True
        else:
            return False

def less_than_six(s):
    if 2 <= len(s) <= 6:
        return True
    else:
        return False

def no_pm(s):
    if s.isalnum():
        return True
    else:
        return False

def mid_num(s):
    for char in s:
        if char.isdigit():
            index = s.index(char)
            if s[index:].isdigit() and char != "0":
                return True
            else:
                return False
    return True

main()