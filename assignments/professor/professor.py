import random

# An Extremely Original Idea
def main():
	level = get_level()
	score = 0
	math_problems = generate_integer(level)

	for problem, correct_answer in math_problems.items():
		attempts = 0
		while attempts < 3:
			try:
				answer = int(input(problem))
				if answer == correct_answer:
					score += 1
					break
				else:
					attempts += 1
					print("EEE")
			except ValueError:
				attempts += 1
				pass
		else:
			print(f"{problem}{correct_answer}")
			# print(problem, correct_answer, sep="")
	print(f"Score: {score}")


def get_level():
    while True:
    	try:
	    	level = int(input("Level: "))
	    	if level  in [1, 2, 3]:
	    		return level
	    	else:
	    		continue
    	except ValueError:
    		pass


def generate_integer(level):
	math_problems = {}
	for _ in range(10):
		if level == 1:
			x = random.randint(0, 9)
			y = random.randint(0, 9)
		elif level == 2:
			x = random.randint(10, 99)
			y = random.randint(10, 99)
		elif level == 3:
			x = random.randint(100, 999)
			y = random.randint(100, 999)
		else:
			raise ValueError
		result = f"{x} + {y} = "
		math_problems[result] = x + y
	return math_problems


if __name__ == "__main__":
    main()


'''
Another Solution
import random

def main():
    level = get_level()
    score = 0

    for _ in range(10):
        x, y = generate_integer(level)
        correct_answer = x + y
        attempts = 0

        while attempts < 3:
            try:
                user_answer = int(input(f"{x} + {y} = "))
                if user_answer == correct_answer:
                    score += 1
                    break
                else:
                    attempts += 1
                    if attempts < 3:
                        print("EEE")
                    else:
                        print(f"{x} + {y} = {correct_answer}")
            except ValueError:
                attempts += 1
                if attempts < 3:
                    print("EEE")
                else:
                    print(f"{x} + {y} = {correct_answer}")

    print(f"Score: {score}")

def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level in [1, 2, 3]:
                return level
            else:
                continue
        except ValueError:
            pass

def generate_integer(level):
    if level == 1:
        return random.randint(0, 9), random.randint(0, 9)
    elif level == 2:
        return random.randint(10, 99), random.randint(10, 99)
    elif level == 3:
        return random.randint(100, 999), random.randint(100, 999)
    else:
        raise ValueError()

if __name_ _== "__main__":
    main()
'''