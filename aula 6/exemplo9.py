#Escreva um programa que calcule a soma de todos os elementos
# de uma lista

lista = [10, 40, 20 , 30]
soma = 0
maior = 0
for i in lista:
    soma = soma + i
    if i > maior:
        maior = i
print(f"soma da lista: {soma}")
print(f"maior elemento da lista: {maior}")