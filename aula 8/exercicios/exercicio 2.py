"""
2)Crie um programa em Python que permita cadastrar alguns produtos e suas respectivas quantidades em estoque.
O programa deverá:
Solicitar o nome dos produtos.
Armazenar os nomes em uma lista chamada produtos.
Solicitar a quantidade em estoque de cada produto.
Armazenar as quantidades em uma lista chamada quantidades.
Utilizar try e except para tratar entradas inválidas.
Utilizar raise para gerar erros personalizados quando:
    A quantidade informada for negativa.
    A quantidade informada for maior que 1000.
    O nome do produto estiver vazio.
Exibir todos os produtos e suas respectivas quantidades.
Calcular e exibir o total de produtos em estoque.
Para sair do programa perguntar ao usuário se deseja cadastrar um novo produto
"""

try:
    produtos = []
    quantidades = []
    while True:
        quantidade = int(input("Digite a quantidade do produto: "))
        if quantidade < 0 or quantidade > 1000:
            raise ValueError(f"Quantidade {quantidade} é inválida por não estar no intervalo entre 0 e 1000.")
        quantidades.append(quantidade)
        produto = input("Digite o nome do produto: ")
        if produto == "":
            raise ValueError("Produto não informado.")
        produtos.append(produto)
        parada = input("Deseja sair do programa (s/n)? ").lower()
        while parada != 's' and parada != 'n':
            parada = input("Por favor, informe com 's' ou 'n' para parar o programa: ").lower()
        if parada == 's':
            break   
except ValueError as erro:
    if "invalid literal for int()" in str(erro):
        print("Erro: Quantidade fora do aceitável.")
    else:
        print("Erro: ", erro)
finally:
    total = 0
    for i in range(len(quantidades)):
        print(f"{produtos[i]} tem {quantidades[i]} unidades em estoque.")
        total += quantidades[i]
    print(f"O total de produtos registrados foi {total}.")