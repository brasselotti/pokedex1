# Desafio: Pokédex Incompleta

Script em Python que enriquece uma base de dados incompleta de Pokémon (apenas `id` e `nome`) consultando a [PokeAPI](https://pokeapi.co/), gerando um CSV completo e um arquivo de respostas com análises sobre os dados.

## 📋 Cenário

O time de produto de uma startup fictícia de app de Pokémon exportou uma planilha antiga contendo apenas `id` e `nome` de cada Pokémon. Este projeto consulta a PokeAPI para completar essa base com tipo(s), stats, altura, peso e habilidades, e responde a 5 perguntas de balanceamento de jogo definidas pelo time de produto.

## 🛠️ Tecnologias

- Python 3
- [requests](https://pypi.org/project/requests/) — consumo da PokeAPI
- `csv` (biblioteca padrão) — leitura e escrita dos arquivos CSV

## 📁 Estrutura do projeto

```
poke-api/
├── desafio-pokedex.txt    # Arquivo de descrição do exercício
├── pokedex-script.py      # Script principal: leitura do CSV, consulta à API, geração do CSV completo
├── pokemon_base.csv       # Base de entrada (id, nome)
├── pokemon_completo.csv   # Gerado pelo script — base enriquecida
├── respostas.py           # Funções que calculam as 5 respostas e geram o respostas.txt
├── respostas.txt          # Gerado pelo script — respostas calculadas na execução
└── .gitignore
```

## ▶️ Como rodar

1. Clone o repositório e entre na pasta:
   ```bash
   git clone https://github.com/brasselotti/pokedex1.git
   cd pokedex1
   ```

2. Instale a dependência:
   ```bash
   pip install requests
   ```

3. Execute o script principal:
   ```bash
   python pokedex-script.py
   ```

4. Ao final da execução, dois arquivos serão gerados (ou sobrescritos) na mesma pasta:
   - `pokemon_completo.csv`
   - `respostas.txt`

## 📊 O que o script faz

1. Lê `pokemon_base.csv` com os 30 Pokémon da lista original.
2. Para cada um, consulta `GET https://pokeapi.co/api/v2/pokemon/{nome}` e extrai:
   - Tipo(s)
   - Stats base (HP, Attack, Defense, Special Attack, Special Defense, Speed)
   - Altura e peso
   - Habilidade(s)
3. Trata erros de consulta (nome não encontrado / falha de conexão) sem interromper a execução — o Pokémon problemático é ignorado e o script segue para os demais.
4. Gera `pokemon_completo.csv` com a base enriquecida.
5. Calcula, a partir dos dados obtidos, as respostas para:
   1. Qual Pokémon tem a maior soma total de stats?
   2. Qual tipo tem a maior média de Attack entre os Pokémon da lista?
   3. Quantos Pokémon da lista são do tipo Water?
   4. Quais são os 5 mais rápidos (maior Speed)?
   5. Monte um "time dos sonhos" de 6 Pokémon com a maior soma de stats —
   quais são?
6. Escreve as respostas em `respostas.txt`, geradas no momento da execução.

## ⚠️ Tratamento de erros

Se um nome de Pokémon não for encontrado na API (erro 404) ou ocorrer falha de conexão, o script exibe um aviso no terminal identificando qual consulta falhou e continua processando os demais itens da lista, sem interromper a execução.

## 👤 Autor

Fabiano Brasselotti — projeto desenvolvido como exercício prático do "Workshop Python Além do Básico: Aplicações Reais do Mercado" oferecido pela EBAC no dia 13/07/2026.
