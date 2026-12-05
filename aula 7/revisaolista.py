paises = ['Brasil', 'Estados Unidos', 'China', 'Chile', 'Bolívia']
pais = input("Insira o país que será removido da lista: ")

"""
for i in paises:
    if i.lower() == pais.lower():
        paises.remove(i)
        print(f"País {i} removido da lista!")
        print(f"Paises restantes na lista: {paises}")
        break
    else:
        print("País não encontrado na lista!\n")

"""

if pais in paises:      # Como o Roni fez
    paises.remove(pais)     
    print(f"País {pais} removido da lista!")
    print(f"Paises restantes na lista: {paises}")
else:
    print("País não encontrado na lista!")