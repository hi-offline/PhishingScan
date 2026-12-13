while True:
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
            input("> ")
        elif user_input == 2:
            print("\n" * 100)
            print("Digite a mensagem:")
            input("> ")
        elif user_input == 3:
            print("Fechando o programa...") 
            break    

    # Handles invalid input.               
    else:
        print("Entrada inválida")
        print()
        input("Aperte enter pra continuar")