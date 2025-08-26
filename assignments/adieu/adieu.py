import inflect


def main():
    p = inflect.engine()
    names = []

    while True:
        try:
            name = input("Names: ")
            names.append(name)
        except EOFError:
            names = p.join(names)
            print("Adieu, adieu, to", names)
            return

main()