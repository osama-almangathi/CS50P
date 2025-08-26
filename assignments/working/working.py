import re


def main():
    print(convert(input("Hours: ")))


def convert(s):
    time = re.search(r"^(\d{1,2}):?(\d{2})? (AM|PM) to (\d{1,2}):?(\d{2})? (AM|PM)$", s, re.IGNORECASE)
    if time:
        # Checking if there any minutes | raising ValueError
        if time.group(2):
            if int(time.group(2)) >= 60:
                raise ValueError
        if time.group(5):
            if int(time.group(5)) >= 60:
                raise ValueError

        # Start Time
        start_hour = int(time.group(1))
        if time.group(3) == "PM" and start_hour != 12:
            start_hour += 12
        elif time.group(3) == "AM" and start_hour == 12:
            start_hour -= 12
        if time.group(2) == None:
            start_time = f"{start_hour:02}:00"
        else:
            start_time = f"{start_hour:02}:{time.group(2)}"

        # End Time
        end_hour = int(time.group(4))
        if time.group(6) == "PM" and end_hour != 12:
            end_hour += 12
        elif time.group(6) == "AM" and end_hour == 12:
            end_hour -= 12
        if time.group(5) == None:
            end_time = f"{end_hour:02}:00"
        else:
            end_time = f"{end_hour:02}:{time.group(5)}"

        # Return Time in 24-hour format
        time = f"{start_time} to {end_time}"
        return time

    else:
        raise ValueError

if __name__ == "__main__":
    main()