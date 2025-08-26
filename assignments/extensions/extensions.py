'''
Problem Set 1: File Extensions
1- Prompting the user
2- Checking the file's extension
3- Outputting the file's media type
'''

def main():
    # Prompt the user
    user_input = input("File name: ").lower().strip()
    # Check the file extension
    if user_input.endswith(".gif"):
        print("image/gif")
    elif user_input.endswith(".jpeg") or user_input.endswith(".jpg"):
        print("image/jpeg")
    elif user_input.endswith(".png"):
        print("image/png")
    elif user_input.endswith(".pdf"):
        print("application/pdf")
    elif user_input.endswith(".txt"):
        print("text/plain")
    elif user_input.endswith(".zip"):
        print("application/zip")
    else:
        print("application/octet-stream")

main()