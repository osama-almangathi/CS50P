'''
Problem Set 1: Meal Time
1- Prompting the user for the time
2- Converting the time
3- Outputting the result
'''

def main():
    # prompting the user for the time
    user_time = input("What time is it? ")
    # Converting the time
    user_time = convert(user_time)
    # Outputting the result
    if 7 <= user_time <= 8:
        print("breakfast time")
    elif 12 <= user_time <= 13:
        print("lunch time")
    elif 18 <= user_time <= 19:
        print("dinner time")

# Conver function
def convert(time):
    hours, minutes = time.split(":")
    hours = float(hours)
    minutes = float(minutes) / 60
    return hours + minutes


if __name__ == "__main__":
    main()
