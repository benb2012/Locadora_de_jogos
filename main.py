from jogos  import *
from clientes import *
from locacao import *
from persistencia import *

jogos=[]

clientes = []

locacoes = []

jogos = carregar_jogos()
clientes = carregar_clientes()
locacoes = carregar_locacoes()


while True:

    print("\n===== LOCADORA DE JOGOS =====")
    print("1 - Cadastrar jogo")
    print("2 - Listar jogos")
    print("3 - Cadastrar cliente")
    print("4 - Listar clientes")
    print("5 - Realizar locação")
    print("6 - Listar locações")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":

        titulo = input("Título: ")
        plataforma = input("Plataforma: ")
        genero = input("Gênero: ")
        valor_pd = float(input("Valor por dia: "))
        copias = int(input("Quantidade de cópias: "))

        cadastrar_jogo(jogos, titulo, plataforma, genero, valor_pd, copias)
        salvar_jogos(jogos)

    elif opcao == "2":

        listar_jogos(jogos)

    elif opcao == "3":

        nome = input("Nome: ")
        telefone = input("Telefone: ")

        cadastrar_clientes(clientes, nome, telefone)
        salvar_clientes(clientes)

    elif opcao == "4":

        listar_clientes(clientes)

    elif opcao == "5":

        cliente = input("Nome do cliente: ")
        jogo = input("Título do jogo: ")
        dias = int(input("Quantidade de dias: "))

        realizar_locacao(jogos, locacoes, cliente, jogo, dias)

        salvar_jogos(jogos)
        salvar_locacoes(locacoes)

    elif opcao == "6":

        for indice, locacao_atual in enumerate(locacoes):
            print(f"\n== Locação {indice + 1} ==")
            print(f"Cliente: {locacao_atual['cliente']}")
            print(f"Jogo: {locacao_atual['Jogo_locado']}")
            print(f"Dias: {locacao_atual['Tempo_locacao']}")
            print(f"Valor: R$ {locacao_atual['Valor']:.2f}")

    elif opcao == "0":

        print("Programa encerrado.")
        break

    else:

        print("Opção inválida!")