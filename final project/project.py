import sys
import csv
import re
import os
import datetime
import secrets
import string
from tabulate import tabulate
import colorama
from colorama import Fore


colorama.init(autoreset=True)

# Set a first_write flag
first_write = True
# Read and Check if the file is empty
with open("passwords.csv") as file:
    if file.read().strip() != "":
        first_write = False


def main():
    # Check if the user info already exist
    check = check_user()
    if check:
        print(Fore.MAGENTA + f"\nHello, {' '.join(check).title()}")  # Welcome the user
    else:
        # Get the user name
        while True:
            user_name = input("Enter your first and last name: ").title().strip()
            if is_valid_user_name(user_name):
                break
        # Split the name by whitespace
        full_name = user_name.split()
        # Join all first names
        first = " ".join(full_name[:-1])
        # Get the last name
        last = full_name[-1]

        # Get the user birth date
        while True:
            try:
                birth_date = input("Enter your date of birth (DD-MM-YYYY): ").strip()
                if is_valid_date(birth_date):
                    break
                else:
                    print(
                        Fore.RED
                        + f"Invalid date format. Please use (DD-MM-YYYY) format\nNote that you must be at least 12 years old to be allowed to use this program.\nRemember that the month can not be greater than 12; the day greater than 31"
                    )
                    continue
            except ValueError:
                print(
                    Fore.RED
                    + f"Invalid date format. Please use (DD-MM-YYYY) format\nNote that you must be at least 12 years old to be allowed to use this program.\nRemember that the month can not be greater than 12; the day greater than 31"
                )
                continue

        with open("user.csv", "a", newline="") as file:
            user_file = csv.writer(file)
            user_file.writerow([first, last, birth_date])

        print(Fore.MAGENTA + f"\nHello, {first.title()}")  # Welcome the user

    # Show name of the program
    name = "Welcome to Password Vault"
    align_name = name.center(48)
    print(
        Fore.BLUE + "=" * 49, Fore.MAGENTA + align_name, Fore.BLUE + "=" * 49, sep="\n"
    )

    # Viewing the menu to the user
    option = menu()
    # Checking the option
    while True:
        # First Option
        if option == 1:
            tips = strong_password_tips()
            # Print the tips
            print("\n", tabulate(tips, tablefmt="rounded_grid"), "\n", sep="")

            # Reset the option
            enter_to_continue()
            option = menu()

        # Second Option
        elif option == 2:
            default = get_default_strength()
            if default == "y":
                random_password_strength = generate_random_password()
            else:
                # Generate random password
                user_password_strength = control_password_strength()
                random_password_strength = generate_random_password(
                    strength=user_password_strength
                )

            # Get the app/website to which password should be assigned
            app_website_name = validate_website_name()

            # Check if the app/website name exists in the passwords file
            while True:
                if does_website_name_exist(app_website_name):
                    print(
                        Fore.RED
                        + f'The name "{app_website_name}" already exists!\nPlease enter another name'
                    )
                    app_website_name = validate_website_name()
                    continue
                else:
                    break

            # Get the email to which password should be assigned
            while True:
                email = (
                    input(
                        "Enter the email address this password should be assigned to: "
                    )
                    .lower()
                    .strip()
                )
                if is_valid_email(email):
                    print(
                        Fore.GREEN + "Great!",
                        Fore.BLUE + email,
                        Fore.GREEN + "is a Valid Email Address",
                    )
                    break
                else:
                    print(Fore.RED + "Invalid Email Address!")
                    continue

            # Store the password info
            password_data = [
                app_website_name,
                email,
                random_password_strength[0],
                random_password_strength[1],
            ]
            store_password_info(password_data)

            # Reset the option
            enter_to_continue()
            option = menu()

        # Third Option
        elif option == 3:
            view_passwords()

            # Reset the option
            enter_to_continue()
            option = menu()

        # Fourth Option
        elif option == 4:
            update_password_info()

            # Reset the option
            enter_to_continue()
            option = menu()

        # Fifth Option
        elif option == 5:
            delete_one_password()

            # Reset the option
            enter_to_continue()
            option = menu()

        # Sixth Option
        elif option == 6:
            global first_write  # Access the global first_write flag from the outer scope
            delete_all_passwords()

            # Reset the first_write flag
            first_write = True

            # Reset the option
            enter_to_continue()
            option = menu()

        # Seventh Option
        elif option == 7:
            print(Fore.GREEN + "Rest assured, your passwords are safe and sound.")
            print(
                Fore.MAGENTA
                + "Thank you for choosing our program. Have a great day! :)"
            )
            sys.exit()

        # Eighth Option
        elif option == 8:
            while True:
                print(
                    Fore.RED
                    + "Confirm Log out: Are you absolutely certain you want to log out?\nAll your stored passwords will be permanently deleted? This action is irreversible."
                )
                user_deletion_option = input("Enter Yes or No: ").lower().strip()
                if user_deletion_option in ["yes", "y"]:
                    logout_program()
                    print(
                        Fore.GREEN
                        + "You have been logged out of the program successfully.\nAll your personal info and stored passwords have been deleted.\n"
                    )
                    sys.exit()  # Exit program
                if user_deletion_option in ["no", "n"]:
                    print(
                        Fore.GREEN
                        + "Logout Canceled: You are still logged in.\nAll your stored passwords are safe and accessible.\n"
                    )
                    # Reset the option
                    enter_to_continue()
                    option = menu()
                else:
                    continue


# Completed
def menu():
    # Read the menu file
    with open("menu.csv") as file:
        menu_reader = csv.reader(file)
        # Create a list to hold the menu
        menu = []
        for row in menu_reader:
            menu.append([row[0].title(), row[1].title()])

    # Get user option
    while True:
        # Print the menu
        print(tabulate(menu, tablefmt="rounded_grid"), "\n")
        try:
            option = int(input("Enter an option: ").strip())
            if option in [1, 2, 3, 4, 5, 6, 7, 8]:
                break
            else:
                print(Fore.RED + "Invalid option!\n")
                continue
        except ValueError:
            print(Fore.RED + "Invalid Option!\n")
            continue

    return option


# Completed
def check_user():
    with open("user.csv") as file:
        # Read the user file
        user_data = csv.reader(file)
        # Check if the file is empty
        if not any(row for row in user_data):
            return False
    # If the file is not empty, reopen it and extract first names
    with open("user.csv") as file:
        user_reader = csv.reader(file)
        # Get the stored first names
        first = [row[0] for row in user_reader]
        return first


# Completed
def is_valid_user_name(name):
    if re.match(r"^[A-Za-z]{3,20}( [A-Za-z]{3,20})* [A-Za-z-]{3,20}$", name):
        return True
    else:
        print(
            Fore.RED
            + "Invalid Name!\nPlease enter your fall name, including a space between the first and last name.\nEach separate name must be at least 3 and at most 20 letters"
        )
        return False


# Completed
def is_valid_date(date):
    # Match the "YYYY-MM-DD" format
    date_format = r"^\d{1,2}-\d{1,2}-\d{4}$"
    # Validate the format first
    if not re.match(date_format, date):
        return False
    # Extract year, month, and day
    day, month, year = map(int, date.split("-"))
    # Check if month is in the valid range (1-12) and day is in the valid range (1-31)
    return (
        1900 <= year <= (datetime.datetime.now().year - 12)
        and 1 <= month <= 12
        and 1 <= day <= 31
    )


# Completed
def strong_password_tips():
    with open("tips.csv") as file:
        tips_reader = csv.reader(file)
        # Skip the header row
        next(tips_reader)
        # Create a list to hold the menu
        tips = []
        for row in tips_reader:
            tips.append([row[0], row[1].title()])
        return tips


# Completed
def get_default_strength():
    while True:
        standard_strength_option = (
            input("Do you want to use the standard strength option?\nEnter Yes or No: ")
            .lower()
            .strip()
        )
        if standard_strength_option in ["yes", "y"]:
            return "y"
        elif standard_strength_option in ["no", "n"]:
            return "n"
        else:
            print(Fore.RED + "Invalid Input! Please input Yes or No!")
            continue


# Completed
def control_password_strength():
    with open("strength.csv") as file:
        strength_reader = csv.reader(file)
        strengths = []
        for row in strength_reader:
            strengths.append([row[0].title(), row[1].title()])

    while True:
        # Print the strength table
        print("\n", tabulate(strengths, tablefmt="rounded_grid"), "\n", sep="")
        try:
            strength_option = int(input("Enter your desired strength level: ").strip())
            if strength_option in [1, 2, 3, 4]:
                return strength_option
            else:
                continue
        except ValueError:
            print(Fore.RED + "Please choose from the options above!")
            continue


# Completed
def generate_random_password(strength=2):
    if strength == 1:
        length = 20
        strength_description = "very strong"
    elif strength == 2:
        length = 16
        strength_description = "strong"
    elif strength == 3:
        length = 13
        strength_description = "medium"
    else:
        length = 10
        strength_description = "normal"
    characters = string.ascii_letters + string.digits + string.punctuation
    random_password = "".join(secrets.choice(characters) for i in range(length))
    print(
        Fore.GREEN
        + f"\nYour random password with a {strength_description} strength level was generated successfully\nYour password is: ",
        Fore.BLUE + f"{random_password}\n",
    )
    return [random_password, strength_description]


# Completed
def validate_website_name():
    # Continue to prompt the user until they input a valid name
    while True:
        user_input = (
            input(
                "Enter the name of the app or website this password should be assigned to: "
            )
            .lower()
            .strip()
        )
        # Extract the website name or app name from the input
        user_input = extract_website_name(user_input)
        # Check if the name contains any special characters
        if re.search(r"[!@#$%^&*(),;?'\":{}|<>]", user_input):
            print(
                Fore.RED + "App or website name should not contain special characters"
            )
            continue
        # Check if the name is longer than 21 characters

        if not (4 <= len(user_input) <= 21):
            print(
                Fore.RED
                + "The name of the app or website must be between 4 and 21 characters"
            )
            continue
        # If none of the above conditions are met, the name is valid
        print(
            Fore.GREEN + "Great!",
            Fore.BLUE + user_input,
            Fore.GREEN + "is a Valid Name!",
        )
        return user_input


# Completed
def extract_website_name(input_text):
    # Check if the input resembles a URL
    url_match = re.match(
        r"^(https?://)?(www\.)?([a-zA-Z0-9.-]+\.[a-zA-Z]{2,})(/.*)?$", input_text
    )
    if url_match:
        return url_match.group(3)
    else:
        # If not a URL, assume it's the name of the website or app
        return input_text


# Completed
def does_website_name_exist(name):
    with open("passwords.csv", "r", newline="") as file:
        csv_reader = csv.DictReader(file)
        # Iterate the rows
        for row in csv_reader:
            if (
                row["App/Website Name"] == name
            ):  # Because "App/Website Name" is the header for the app/website name column
                return True
    return False


# Completed
def is_valid_email(email):
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    # Use re.match to check if the email matches the pattern
    if re.match(pattern, email):
        return True
    else:
        return False


# Completed
def store_password_info(data):
    global first_write  # Access the global variable from the outer scope
    password_file_header = ["App/Website Name", "Email Address", "Password", "Strength"]

    with open("passwords.csv", "a", newline="") as file:
        password_info_writer = csv.DictWriter(file, fieldnames=password_file_header)
        # password_info_writer.writeheader()
        password_data = [data]

        # Check if it's the first write and add a new line before writing data
        if first_write:
            password_info_writer.writeheader()
            first_write = (
                False  # Set the first_write flag to False after the first write
            )

        # Write the data rows
        for row in password_data:
            password_info_writer.writerow(
                {
                    "App/Website Name": row[0],
                    "Email Address": row[1],
                    "Password": row[2],
                    "Strength": row[3],
                }
            )
        print(Fore.GREEN + "Your Password Info was successfully stored!\n")


# Completed
def view_passwords():
    with open("passwords.csv") as file:
        passwords_reader = csv.DictReader(file)
        passwords_data = []
        for row in passwords_reader:
            passwords_data.append(
                {
                    "App/Website Name": row["App/Website Name"],
                    "Email Address": row["Email Address"],
                    "Password": row["Password"],
                    "Strength": row["Strength"].title(),
                }
            )
        # Check if the passwords file is empty
        if not passwords_data:
            print(Fore.RED + "There are no stored passwords to show!\n")
            return False

        print(
            "\n",
            tabulate(passwords_data, headers="keys", tablefmt="rounded_outline"),
            "\n",
            sep="",
        )


# Completed
def delete_one_password():
    with open("passwords.csv") as file:
        passwords_reader = csv.DictReader(file)
        passwords_data = []
        for row in passwords_reader:
            passwords_data.append(
                {
                    "App/Website Name": row["App/Website Name"].title(),
                    "Email Address": row["Email Address"],
                    "Password": row["Password"],
                    "Strength": row["Strength"].title(),
                }
            )
        if passwords_data:
            while True:
                row_to_delete = (
                    input(
                        "Enter the name of the app/website associated with the password you want to delete: "
                    )
                    .lower()
                    .strip()
                )

                if does_website_name_exist(row_to_delete):
                    rows_to_keep = []

                    # Open the CSV file and read its contents using DictReader
                    with open("passwords.csv", "r", newline="") as file:
                        old_reader = csv.DictReader(file)

                        # Iterate the rows
                        for row in old_reader:
                            # Append all the rows except the one to delete
                            if row["App/Website Name"] != row_to_delete:
                                rows_to_keep.append(row)

                        # Delete the old file
                        os.remove("passwords.csv")

                    # Create a new file from rows_to_keep list
                    with open("passwords.csv", "w", newline="") as file:
                        password_file_header = [
                            "App/Website Name",
                            "Email Address",
                            "Password",
                            "Strength",
                        ]
                        new_writer = csv.DictWriter(file, fieldnames=password_file_header)

                        # Write the header row when there just one row remained
                        new_writer.writeheader()

                        for row in rows_to_keep:
                            new_writer.writerow(row)
                    print(
                        Fore.GREEN
                        + f"The password of the app/website name '{row_to_delete}' was successfully deleted.\n"
                    )
                    return
                else:
                    print(
                        Fore.RED
                        + f"The app/website name '{row_to_delete}' was not found.\n"
                    )
                    return
        else:
            print(Fore.RED + "Sorry, you haven't stored any passwords yet!")
            return


# Completed
def delete_all_passwords():
    global first_write  # Access the global variable from the outer scope
    while True:
        if first_write is False:
            print(
                Fore.RED
                + "Confirm Deletion: Are you absolutely certain you want to delete all your stored passwords? This action is irreversible."
            )
            user_deletion_option = input("Enter Yes or No: ").lower().strip()
            if user_deletion_option in ["yes", "y"]:
                # Open the passwords file with w+ mode truncates the file
                f = open("passwords.csv", "w+")
                f.close()
                print(
                    Fore.GREEN
                    + "All your stored passwords have been deleted successfully.\n"
                )
                return
            elif user_deletion_option in ["no", "n"]:
                print(
                    Fore.GREEN
                    + "Deletion Canceled: Your stored passwords will not be removed. They are safe and still available.\n"
                )
                return
            else:
                print(Fore.RED + "Invalid Input! Please input Yes or No!")
                continue
        else:
            print(Fore.RED + "There are no stored passwords in your vault to delete!")
            break


# Completed
def update_password_info():
    print(
        Fore.MAGENTA
        + "Great news! We're actively working on developing this feature. Stay tuned! :)"
    )


# Completed
def logout_program():
    # Open the passwords file with w+ mode to truncates the file
    passwords_file = open("passwords.csv", "w+")
    passwords_file.close()
    user_file = open("user.csv", "w+")
    user_file.close()


# Completed
def enter_to_continue():
    input("Enter any key and press ENTER to continue: ").strip()


if __name__ == "__main__":
    main()
