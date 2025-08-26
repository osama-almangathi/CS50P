import random



while True:
    try:
        level = int(input("Level: "))
    except ValueError:
        continue
    if level <= 0:
        continue
    r_num = random.randint(1, level)
    break

while True:
    try:
        guess = int(input("Guess: "))
    except ValueError:
        continue
    if guess <= 0:
        continue
    elif guess > r_num:
        print("Too large!")
    elif guess < r_num:
        print("Too small!")
    else:
        print("Just right!")
        break


