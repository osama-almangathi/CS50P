from pyfiglet import Figlet
import random
import sys


def main():
    figlet = Figlet()
    fonts = figlet.getFonts()

    if len(sys.argv) == 1:
        txt = input("Input: ")
        index = random.randint(0, len(fonts) - 1)
        f = fonts[index]
        figlet.setFont(font=f)
        print(figlet.renderText(txt))

    elif len(sys.argv) == 3:
        if sys.argv[1] == "-f" or sys.argv[1] == "--font" and sys.argv[2] in fonts:
            txt = input("Input: ")
            f = sys.argv[2]
            figlet.setFont(font=f)
            print(figlet.renderText(txt))
        else:
            sys.exit("Invalid usage")

    else:
        sys.exit("Invalid usage")

main()