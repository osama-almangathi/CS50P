import sys
import csv


def main():
	students = []
	
	if len(sys.argv) < 3:
		sys.exit("Too few command-line arguments")
	elif len(sys.argv) > 3:
		sys.exit("Too many command-line arguments")
	elif not sys.argv[1].lower().endswith(".csv") or not sys.argv[2].lower().endswith(".csv"):
		sys.exit("Not a CSV file")
	else:
		try:
			with open(sys.argv[1]) as file:
				reader = csv.DictReader(file)
				for row in reader:
					last, first = row["name"].replace(" ", "").split(",")
					house = row["house"]
					students.append({"first": first, "last": last,"house": house })
		except FileNotFoundError:
			sys.exit(f"Could not read {sys.argv[1]}")

		with open(sys.argv[2], "w") as file:
			writer = csv.DictWriter(file, fieldnames = ["first", "last", "house"])
			writer.writeheader()
			for student in students:
				writer.writerow(student)

main()