import csv
import requests
import time
from respostas import gerar_respostas_txt

# Função para ler o documento .csv
def ler_csv_base(doc):
    pokemons = []
    with open(doc, newline="", encoding="utf-8") as arquivo:
        reader = csv.DictReader(arquivo)
        for row in reader:
            pokemons.append({'id': row['id'].strip(), 'nome': row['nome'].strip()})
    return pokemons

# Função para obter mais de um slot de atributos
def extrair_slots(lista, chave):
    slots = []
    for item in lista:
        slots.append(item[chave]['name'])
    return slots

# Função para detalhar um pokemon
def buscar_pokemon(nome):
    url = f"https://pokeapi.co/api/v2/pokemon/{nome}"
    
    # Tratamento de exceção
    try:
        resposta = requests.get(url, timeout=10)
    except requests.exceptions.RequestException as erro:
        print(f"Erro de conexão ao buscar {nome}: {erro}")
        return None
    
    if resposta.status_code != 200:
        if resposta.status_code == 404:
            print(f"Pokémon '{nome}' não encontrado (verifique o nome digitado)")
        else:
            print(f"Erro ao buscar '{nome}': código {resposta.status_code}")
        return None
    
    dados = resposta.json()

    # Tipo 
    lista_tipos = extrair_slots(dados['types'], 'type')
    tipos_str = ", ".join(lista_tipos)

    # Stats
    dict_stats = {}
    for stat in dados['stats']:
        nome_stat = stat['stat']['name']
        valor_stat = stat['base_stat']
        dict_stats[nome_stat] = valor_stat

    # Altura e peso
    altura = dados['height']
    peso = dados['weight']

    # Habilidades
    lista_habilidades = extrair_slots(dados['abilities'], 'ability')
    habs_str = ", ".join(lista_habilidades)

    resultado = {
        'id': dados['id'],
        'nome': dados['name'],
        'tipo(s)': tipos_str,
        'hp': dict_stats['hp'],
        'attack': dict_stats['attack'],
        'defense': dict_stats['defense'],
        'special-attack': dict_stats['special-attack'],
        'special-defense': dict_stats['special-defense'],
        'speed': dict_stats['speed'],
        'altura': altura,
        'peso': peso,
        'habilidade(s)': habs_str,
    }
    return resultado


def buscar_todos(lista):
    resultados = []
    for pokemon in lista:
        nome = pokemon['nome']
        print(f"Consultando: {nome}...")
        dados = buscar_pokemon(nome)
        if dados is not None:
            resultados.append(dados)
        time.sleep(0.1)
    return resultados


def gerar_csv_completo(lista_dados, caminho):
    fieldnames = list(lista_dados[0].keys())
    
    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=fieldnames)
        escritor.writeheader()
        for item in lista_dados:
            escritor.writerow(item)


if __name__ == "__main__":
    # TESTE PARA DETALHAR UM POKEMON
    # dados_pikachu = buscar_pokemon('charizard')
    # print(dados_pikachu)


    # TESTE PARA LER CSV BASE
    # resultado = ler_csv_base("pokemon_base.csv")
    # print(resultado)


    # TESTE PARA LISTAR TODOS
    # lista_pokemons = ler_csv_base("pokemon_base.csv")
    # teste = buscar_todos(lista_pokemons)
    # print(f"\nTotal buscado: {len(lista_pokemons)}")
    # print(f"Total com sucesso: {len(teste)}")


    # TESTE PARA GERAR CSV FINAL E RESPOSTAS
    lista_pokemons = ler_csv_base("pokemon_base.csv")
    pokemons_completos = buscar_todos(lista_pokemons)
    print(f"\nTotal buscado: {len(lista_pokemons)}")
    print(f"Total com sucesso: {len(pokemons_completos)}")
    gerar_csv_completo(pokemons_completos, "pokemon_completo.csv")
    gerar_respostas_txt(pokemons_completos, "respostas.txt")