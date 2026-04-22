import os
os.system('cls' if os.name == 'nt' else 'clear')

avioes = [0] * 4
assentos = [0] * 4
reservas = []

while True:
    print("\n1 - Cadastrar aviões")
    print("2 - Cadastrar assentos")
    print("3 - Reservar passagem")
    print("4 - Consultar por avião")
    print("5 - Consultar por passageiro")
    print("6 - Sair")

    try:
        opcao = int(input("Escolha uma opção: "))
    except:
        print("Digite um número válido!")
        continue

    if opcao == 1:
        for i in range(4):
            while True:
                av = int(input(f"Número do avião {i+1}: "))
                if av in avioes:
                    print("Avião já cadastrado! Digite outro número.")
                else:
                    avioes[i] = av
                    break

    elif opcao == 2:
        if 0 in avioes:
            print("Cadastre os aviões primeiro!")
        else:
            for i in range(4):
                assentos[i] = int(input(f"Assentos do avião {avioes[i]}: "))

    elif opcao == 3:
        if 0 in avioes:
            print("Cadastre os aviões primeiro!")
        elif len(reservas) >= 20:
            print("Limite de reservas atingido!")
        else:
            print("\nAviões disponíveis:")
            for i in range(4):
                print(f"Avião: {avioes[i]} | Assentos disponíveis: {assentos[i]}")

            num = int(input("Digite o número do avião: "))

            if num in avioes:
                i = avioes.index(num)

                if assentos[i] > 0:
                    nome = input("Nome do passageiro: ")

                    reservas.append([num, nome])
                    assentos[i] -= 1

                    print("Reserva realizada com sucesso!")
                else:
                    print("Não há assentos disponíveis para este avião!")
            else:
                print("Este avião não existe!")

    elif opcao == 4:
        if 0 in avioes:
            print("Cadastre os aviões primeiro!")
        else:
            print("\nAviões disponíveis:")
            for i in range(4):
                print(f"Avião: {avioes[i]}")

            num = int(input("Digite o número do avião: "))

            if num in avioes:
                encontrou = False

                for r in reservas:
                    if r[0] == num:
                        print("Passageiro:", r[1])
                        encontrou = True

                if not encontrou:
                    print("Não há reservas realizadas para este avião!")
            else:
                print("Este avião não existe!")

    elif opcao == 5:
        nome = input("Nome do passageiro: ")
        encontrou = False

        for r in reservas:
            if r[1].lower() == nome.lower():
                print("Avião:", r[0])
                encontrou = True

        if not encontrou:
            print("Não há reservas realizadas para este passageiro!")

    elif opcao == 6:
        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida!")