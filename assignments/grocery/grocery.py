def main():
    g_list = []
    while True:
        try:
            prompt = input()
            g_list.append(prompt)
            g_list.sort()
        except EOFError:
            g_dict = { i : g_list.count(i) for i in g_list}
            print()
            for k in g_dict:
                print(g_dict[k], k.upper())
            return

main()