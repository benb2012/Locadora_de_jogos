

def cadastrar_jogo(lista,titulo, plataforma, genero, valor_pd, copias):
    jogo = {"titulo": titulo,
            "plataforma": plataforma,
            "genero": genero,
            "valorpd":valor_pd,
            "copias":copias}
    lista.append(jogo)

def listar_jogos(lista):
    for indice,i in enumerate(lista):
        print(f"==Jogo {indice +1} ==")
        print(f"Titulo:{i["titulo"]}")
        print(f"Plataforma:{i["plataforma"]}")
        print(f"Gênero:{i["genero"]}")
        print(f"Valor por dia:{i["valorpd"]}")
        print(f"Copias disponiveis:{i["copias"]}")
