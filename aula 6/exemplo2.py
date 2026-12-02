nomes = ["Ana", "Roberto", "Carlos", "Sandro"]

procurar = input("Digite o nome a ser procurado: ")

            # Padronizar a entrada do usuário
# .strip() para remover espaços em branco
# .upper() para deixar tudo maiúsculo
# .lower() para deixar tudo minúsculo

for nome in nomes:
    if procurar.lower() == nome.lower(): # ele vai ler só quando chegar aqui no if ele vai deixar tudo minusculo
        print("Nome encontrado!")
        break
else:
    print("Nome não encontrado!")