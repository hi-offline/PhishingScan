while True:
    link = ""
    analyze_link = False

    # Prints the main menu and available options to the console.
    print("\n" * 100)
    print("=======MENU=======")
    print()
    print("1- Escanear link")
    print("2- Escanear messagem")
    print("3- Sair")
    print()
    print("Escolha sua opção(1-3):")

    # Initializes the input validation.
    valid_input = True
    user_input = input("> ")

    # Checks each character of the user's input.
    for character in user_input:
        if character not in "123":
            valid_input = False

    # Processes the selected menu option.
    if valid_input == True and user_input in ("1", "2", "3"):
        user_input = int(user_input)

        if user_input == 1:
            print("\n" * 100)
            print("Digite o link:")
            link = input("> ")
            analyze_link = True

        elif user_input == 2:
            print("\n" * 100)
            print("Digite o texto (digite -y em uma linha separada para terminar):")

            message = ""

            # Receives multiple lines of text.
            while True:
                message_line = input("> ")

                if message_line == "-y":
                    break

                message += message_line + " "

            link = ""
            capturing = False
            position = 0

            # Extracts the first link from the message.
            while position < len(message):
                if message[position:position+8] == "https://" or message[position:position+7] == "http://" or message[position:position+4] == "www.":
                    capturing = True

                if capturing:
                    if message[position] == " ":
                        break
                    link += message[position]

                position += 1

            analyze_link = True

        elif user_input == 3:
            print("Fechando o programa...")
            break

    # Handles invalid input.
    else:
        print("Entrada inválida")
        print()
        input("Aperte Enter pra continuar")

    # Central analysis system.
    if analyze_link == True:

        # Initializes the risk score.
        score = 0

        if link != "":
            if link[0:7] == "http://":
                score += 10

            has_ip = True
            dots = 0

            if link[0:7] == "http://":
                domain = link[7:]
            elif link[0:8] == "https://":
                domain = link[8:]
            else:
                domain = link

            for character in domain:
                if character == "/":
                    break
                elif character == ".":
                    dots += 1
                elif character not in "0123456789":
                    has_ip = False

            if has_ip == True and dots == 3:
                score += 25

            suspicious_words = ["login", "verify", "password", "account", "secure", "update", "bank", "confirm"]

            for word in suspicious_words:
                if word in link:
                    score += 10
                    break

            if len(link) > 75:
                score += 5

            if "bit.ly" in link or "tinyurl.com" in link or "t.co" in link:
                score += 15

            if score > 100:
                score = 100

        # Displays the analysis.
        print("\n======= ANÁLISE DE RISCO =======")

        if link != "":
            print("Link encontrado:", link)
            print("Pontuação:", score, "/ 100")

            if score <= 19:
                print("Risco: Muito baixo")
            elif score <= 39:
                print("Risco: Baixo")
            elif score <= 59:
                print("Risco: Moderado")
            elif score <= 79:
                print("Risco: Alto")
            else:
                print("Risco: Crítico")
        else:
            print("Nenhum link encontrado.")

        input("\nAperte Enter para continuar...")
