# Soma os 6 stats base de um Pokémon.
def soma_stats(pokemon):
    return (
        pokemon['hp']
        + pokemon['attack']
        + pokemon['defense']
        + pokemon['special-attack']
        + pokemon['special-defense']
        + pokemon['speed']
    )


# Pergunta 1: Qual Pokémon tem a maior soma total de stats?
def pokemon_maior_soma_stats(lista_pokemons):
    return max(lista_pokemons, key=soma_stats)


# Pergunta 2: Qual tipo tem a maior média de Attack?
def tipo_maior_media_attack(lista_pokemons):
    soma_attack_por_tipo = {}
    contagem_por_tipo = {}

    for pokemon in lista_pokemons:
        tipos = pokemon['tipo(s)'].split(", ")
        for tipo in tipos:
            soma_attack_por_tipo[tipo] = soma_attack_por_tipo.get(tipo, 0) + pokemon['attack']
            contagem_por_tipo[tipo] = contagem_por_tipo.get(tipo, 0) + 1

    media_por_tipo = {
        tipo: soma_attack_por_tipo[tipo] / contagem_por_tipo[tipo]
        for tipo in soma_attack_por_tipo
    }

    tipo_campeao = max(media_por_tipo, key=media_por_tipo.get)
    media_campea = media_por_tipo[tipo_campeao]

    return tipo_campeao, media_campea


# Pergunta 3: Quantos Pokémon da lista são do tipo Water?
def contar_tipo_water(lista_pokemons):
    contador = 0
    for pokemon in lista_pokemons:
        tipos = pokemon['tipo(s)'].split(", ")
        if "water" in tipos:
            contador += 1
    return contador


# Pergunta 4: Quais são os 5 mais rápidos (maior Speed)?
def top_5_mais_rapidos(lista_pokemons):
    ordenado_por_speed = sorted(lista_pokemons, key=lambda p: p['speed'], reverse=True)
    return ordenado_por_speed[:5]


# Pergunta 5: Time de 6 Pokémon com maior soma de stats.
def time_dos_sonhos(lista_pokemons):
    ordenado_por_soma = sorted(lista_pokemons, key=soma_stats, reverse=True)
    return ordenado_por_soma[:6]


# Junta as 5 respostas calculadas e escreve no arquivo respostas.txt.
def gerar_respostas_txt(lista_pokemons, caminho="respostas.txt"):
    linhas = []
    linhas.append("Respostas - Desafio da Pokédex Incompleta")
    linhas.append("=" * 45)
    linhas.append("")

    # Pergunta 1
    campeao = pokemon_maior_soma_stats(lista_pokemons)
    linhas.append(
        f"1. Pokémon com maior soma total de stats: {campeao['nome'].title()} "
        f"(soma = {soma_stats(campeao)})"
    )

    # Pergunta 2
    tipo_campeao, media_campea = tipo_maior_media_attack(lista_pokemons)
    linhas.append(
        f"2. Tipo com maior média de Attack: {tipo_campeao} "
        f"(média = {media_campea:.2f})"
    )

    # Pergunta 3
    qtd_water = contar_tipo_water(lista_pokemons)
    linhas.append(f"3. Quantidade de Pokémon do tipo Water: {qtd_water}")

    # Pergunta 4
    top5 = top_5_mais_rapidos(lista_pokemons)
    texto_top5 = ", ".join(f"{p['nome'].title()} ({p['speed']})" for p in top5)
    linhas.append(f"4. Top 5 mais rápidos (Speed): {texto_top5}")

    # Pergunta 5
    time_sonhos = time_dos_sonhos(lista_pokemons)
    texto_time = ", ".join(f"{p['nome'].title()} ({soma_stats(p)})" for p in time_sonhos)
    linhas.append(f"5. Time dos sonhos (6 maiores somas de stats): {texto_time}")

    with open(caminho, "w", encoding="utf-8") as arquivo:
        arquivo.write("\n".join(linhas))
        arquivo.write("\n")

    return linhas