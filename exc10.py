while True:
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        tarefa = input("Digite a tarefa: ")
        arquivo = open("tarefas.txt", "a")
        arquivo.write(tarefa + "\n")
        arquivo.close()

    elif opcao == "2":
        arquivo = open("tarefas.txt", "r")
        tarefas = arquivo.readlines()
        arquivo.close()
        numero = 1
        for t in tarefas:
            print(numero, "-", t)
            numero += 1
    elif opcao == "3":
        break
    else:
        print("Opção inválida")