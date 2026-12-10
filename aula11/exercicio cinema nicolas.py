def mapa(sala):
    for f in range(0,10):
        for p in range(0,12):
            print(sala[f][p], end=" ")
        print()

def reserva(fileira, poltrona):
    try:
        if sala[fileira][poltrona] == 0:
            sala[fileira][poltrona] = 1
            print("Assento reservado com sucesso!")
            return True
        else:
            print("Assento já reservado.")
            return False
    except IndexError:
        print("Fileira ou poltrona inválidos.")

sala = []
for i in range(10):
    sala.append([0] * 12)

total = 0
fileira = 0
poltrona = 0

while True:
    if total == 120: break
    
    mapa(sala)

    print("Digite a fileira e a poltrona do assento (ou -1 para finalizar):")
    fileira = int(input())
    poltrona = int(input())

    opcao = input("Digite s/n para continuar com as compras: ").lower()
    while opcao != 's' and opcao != 'n':
        opcao = input("Digite uma opção válida (s/n): ").lower()
    
    if reserva(fileira - 1, poltrona - 1): total += 1

    if opcao == 'n':
            break

mapa(sala)
print(f"O total a ser pago é R${total * 25},00.")
print(f"Assentos reservados: {total}, {(total/120)*100:.2f}% do total")
print(f"Assentos livres: {120-total}, {((120-total)/120)*100:.2f}% do total")