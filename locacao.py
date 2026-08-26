

def realizar_locacao(jogos,locacoes,cliente, jogo_titulo, tempo):
    for i in jogos:
        if i["titulo"]==jogo_titulo:
            valor = 0
            valor = i["valorpd"]
            if i["copias"] <= 0:
                print("Não há cópias disponíveis.")
                return
            i["copias"] -= 1
            if tempo>3:
                desconto = 0.05
            if tempo>7:
                desconto = 0.10
            if tempo<=3:
                desconto = 0

            vxt = valor*tempo
            valor_final= (vxt) - (vxt*desconto)
    
            locado = {"cliente":cliente,
               "Jogo_locado":jogo_titulo,
               "Tempo_locacao":tempo,
               "Valor": valor_final}
            locacoes.append(locado)
            return
    print("jogo não encontrado")


