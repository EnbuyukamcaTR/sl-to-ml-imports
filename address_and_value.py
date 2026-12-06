def addressAndValue():
    import os
    import re
    adress = {
    '0-0-0': 0
    }
    def startup():
        print("Loading...")
        print(adress.keys())
        for a in range(1, 26):
            for b in range(1, 26):
                for c in range(1, 26):
                    adress["{}-{}-{}".format(a, b, c)] = 0
        print(adress.keys())
        os.system("cls")
        print("Loaded")
        os.system("pause")
        os.system("cls")
    startup()
    while True: # main script
        choose = 1
        while choose == 1:
            os.system("cls")
            print("Option 1 - List adresses")
            print("Option 2 - Edit/View adress value")
            option = input("Choose option: ")
            if option == "1":
                choose = 0
            elif option == "2":
                choose = 0
        def list_adresses():
            os.system("cls")
            choose = 1
            while choose == 1:
                print("1 - Sequencial mode")
                print("2 - Dictionary dump mode")
                option2 = input("Choose sub-mode: ")
                if option2 == "1":
                    choose = 0
                elif option2 == "2":
                    choose = 0
            def sequencial():
                for a in range(1, 26):
                    for b in range(1, 26):
                        for c in range(1, 26):
                            key = "{}-{}-{}".format(a, b, c)
                            print(a, ", ", b, ", ", c, " = ", adress[key])
            def dump():
                for key, value in adress.items():
                    print(key, value)
            if option2 == "1":
                sequencial()
            elif option2 == "2":
                dump()
            os.system("pause")
        def adress_configure():
            print("Syntax: N-N-N")
            selectedAdress = input("Enter adress: ")
            pattern = r"^\d+-\d+-\d+$"
            if re.match(pattern, selectedAdress):
                print("Valid syntax")
            else:
                print("Invalid Syntax")
                os.system("pause")
                os.system("exit")
            choose = 1
            while choose == 1:
                os.system("cls")
                print("Address: ", selectedAdress)
                print("Address value: ", adress[selectedAdress])
                print("1 - Change Value")
                option2 = input("Choose: ")
                if option2 == "1":
                    choose = 0
                    option = 1
            def changevalue():
                os.system("cls")
                print("Address: ", selectedAdress)
                print("Address value: ", adress[selectedAdress])
                newvalue = input("Enter Value: ")
                adress[selectedAdress] = newvalue
                print("Success")
                os.system("pause")
            changevalue()
        if option == "1":
            list_adresses()
        elif option == "2":
            adress_configure()
addressAndValue()
