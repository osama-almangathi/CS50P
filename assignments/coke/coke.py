'''
Problem Set 1: Meal Time
1- Prompting the user
2- Informing the user of the amount due each time he inputs
3- Outputting the result
'''


def main():
    amount = 50
    change = 0
    print(f"Amount Due: {amount}")
    while not amount <= 0:
        coin = int(input("Insert Coin: "))
        if coin == 5:
            amount = amount - 5
            if amount >= 0:
                print(f"Amount Due: {amount}")
            else:
                print("Amount Due: 0")
        elif coin == 10:
            amount = amount - 10
            if amount >= 0:
                print(f"Amount Due: {amount}")
            else:
                print("Amount Due: 0")
        elif coin == 25:
            amount = amount - 25
            if amount >= 0:
                print (f"Amount Due: {amount}")
            else:
                print("Amount Due: 0")
        else:
            print(f"Amount Due: {amount}")
    print(f"Change Owed: {change - amount}")

main()