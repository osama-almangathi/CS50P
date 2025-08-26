# Password Vault
#### Video Demo:  <https://youtu.be/HVXy6ytVtjU>
#### Description:
My project's main goal is to generate strong random passwords and store them in a separate CSV file. First, my project checks if there is a user already logged in. If so, it welcomes the user and shows him the `menu`, which explains all the options the user can input. But if not, it asks the user for his first and last name, and it validates the user's name. If the user's name is valid, it prompts the user to ,input his date of birth in a specific format YYYY-MM-DD. If the user's birth date is valid, it goes on and stores all his information in the `user.csv` file. Then it welcomes him and shows him the options `menu`.

Project Files:
1. **project.py**: is the main file which contains all the code.
2. **test_project.py**: contains the unit test for the main file.
3. **user.csv**: stores the user's personal information (name, age, and birth date)
4. **menu.csv**: contains the information of the menu that is shown to user.
5. **tips.csv**: contains the tips information that are shown to user when the first option (Nr. 1) is chosed.
6. **strength.csv**: contains the levels information of the password when the scond option (Nr. 2) is chosed.
7. **passwords.csv**: stores the infomrmation of the randomly generated passwords

There are eight different options from which the user can choose:
1. The first option gives the user `professional tips` to create a strong password in case the user wants himself to create a password.
<br>
2. The second option `generates a random password`. First, it prompts the user whether he wants to use the standard strength level. If so, it automatically generates a password of 16-characters length. If not, it shows the user a table of different strength levels, then based on the user's choice the generated random password's length could be 10, 13, 16 or 20 characters. At this point, the project prompts the user to enter the name of the app or website to which the generated random password should be assigned. If the user inputs a URL, it extracts its name and domain, and if the user inputs a name, it considers it as an application name. Thereafter, it prompts the user again to input the email that the generated random password should be assigned to, and sure it validates the email. If the email is valid, it stores all password info in order and in separated columns called "app/website name, email, password and strength level" in a CSV file called passwords.
<br>
3. The third option `views all the passwords` that are stored in the passwords.csv file. But first, it checks whether there are stored passwords from the first place. if so, it shows them to the user as table and if not, it informs the user that there are no stored passwords to show.
<br>
4. The fourth option is `under development`. If the user inputs it, he gets a message that this feature is being under development. I wanted to add realism to my project. :)
<br>
5. The fifth option enables the user to `delete a specific password` (whole row in the csv file). First, it prompts him for the app/website name with which the password is associated, then it checks whether it exists. If so, it deletes the whole row, and if not, it informs the user that there is no stored app/website with this name. The mechanism I used to achieve this is somewhat complicated. First, if my project finds the desired app/website name to delete, it gets all the rows except the row to delete, and stores them in a list `row_to_keep`. Next, it deletes the whole `passwords.csv` file using `os.remove()`, and lastly it creates a new file with the same name and writes all the rows in `rows_to_keep` list.
<br>
6. The sixth option `deletes all the stored passwords`. But before that, it prompts the user if he is certain of doing this, if yes, it goes on and permanently deletes them, and if not, it keeps them.
<br>
7. The seventh option enables the user to `quit the program` but keeps all his personal info, and all his stored passworinSo, if he logs in again (run the program again), the program does not prompt him for his name and birth date.
<br>
8. The eight and last option enables the user to `log out of the program`, and at the same time deletes all his personal info, and all his stored passwords.
<br>
Generally I used just python, because of its readability and ease of use.
To run the project, just write the python command followed by `project.py` normally in the terminal; it gets no command-line arguments.
