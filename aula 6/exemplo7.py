frutas = ["morango", "tangerina", "abacaxi", "uva"]

frutas = frutas + ["carambola"]
frutas.append("laranja") # insere o elemento no final da lista
frutas.insert(0,"banana") # insere o elemento na posição desejada
frutas.append(input("Digite uma fruta: "))
frutas.remove("uva") # remove o elemento da lista
frutas.pop() # remove o último elemento da lista
del frutas[0] # remove o elemento da posição desejada
print(frutas)
