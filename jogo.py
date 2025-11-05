def criar_baralho(copias=1, com_coringa=False, embaralhar=False):
    naipe_simbolos = {
    'Copas': '♥',
    'Ouros': '♦',
    'Paus': '♣',
    'Espadas': '♠',
    'Coringa': '🃏'
}
    naipes = ['Copas', 'Ouros', 'Paus', 'Espadas']
    valores = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    baralho = []

    for carta in range(copias):
        for naipe in naipes:
            for valor in valores:
                baralho.append(f"{valor} {naipe_simbolos[naipe]}")
        if com_coringa:
            baralho.append(f"Coringa {naipe_simbolos['Coringa']}")
            baralho.append(f"Coringa {naipe_simbolos['Coringa']}")

    if embaralhar:
        import random
        random.shuffle(baralho)

    return baralho


def mostrar_baralho(baralho):
    print(f"Quantidade de cartas no baralho: {len(baralho)}")
    print("Cartas no baralho:")
    print(", ".join(baralho))


def distribuir_cartas(baralho, num_jogadores, cartas_por_jogador):
    maos = {f'Jogador {jogador+1}': [] for jogador in range(num_jogadores)}

    for carta in range(cartas_por_jogador):
        for jogador in range(num_jogadores):
            if baralho:
                maos[f'Jogador {jogador+1}'].append(baralho.pop(0))
    return maos


def mostrar_mao_jogadores(maos):
    for jogador, mao in maos.items():
        print(f"Mão do {jogador}: {', '.join(mao)}")

# Criando o baralho
baralho = criar_baralho(copias=2, com_coringa=True, embaralhar=True)

# Mostrando o baralho
mostrar_baralho(baralho)

# Distribuindo cartas para os jogadores
num_jogadores = 4
cartas_por_jogador = 5
maos = distribuir_cartas(baralho, num_jogadores, cartas_por_jogador)

# Mostrando a mão de cada jogador
mostrar_mao_jogadores(maos)

# Mostrando o baralho após distribuir as cartas
mostrar_baralho(baralho)