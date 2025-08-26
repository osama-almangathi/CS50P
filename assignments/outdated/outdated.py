def main():
	months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
	while True:
		prompt = input("Date: ").strip().capitalize()
		if "," in prompt:
			prompt = prompt.replace(",", "")
			month, day, year = prompt.split(" ")
			if month in months:
				month = months.index(month) + 1
		elif "/" in prompt:
			month, day, year = prompt.split("/")
		else:
			continue
		try:
			if int(day) > 31 or int(month) > 12:
				continue
			else:
				break
		except ValueError:
			pass
	print(f"{year}-{int(month):02}-{int(day):02}")
main()