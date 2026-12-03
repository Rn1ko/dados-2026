paises = ["Brasil", "França", "Alemanha", "Irã", "Chile"]

pais = input("Digite o nome do país: ")
#achou = True
for i in paises:
    if i.lower() == pais.lower():
        print("Pais encontrado!")
        #achou = False
        break
    else: 
        print("Pais não encontrado!")
        break