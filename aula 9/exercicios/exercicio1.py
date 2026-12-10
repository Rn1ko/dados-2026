"""
1)Analise a tupla
numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)
Faça um programa que informe:
Quantidade de elementos:
Maior número:
Menor número:
Soma:
Média:
Quantidade de pares:
Quantidade de ímpares:
Quantidade de números maiores que 20:
Quantidade de números menores que 10:
"""
numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)

print(f"Tem {len(numeros)} numeros na tulpa") 
print(f"O maior número é {max(numeros)}")
print(f"O maior número é {min(numeros)}")
soma=0
for i in numeros:
    soma += i
print(f"A soma de todos os números é : {soma}")

media=0
media += soma/len(numeros)
print(f"A média dos números é : {media}")

pares =0 
impares =0 

for n in numeros:
    if n%2==0:
        pares += 1
    else: 
        impares += 1
print(f"Quantidade de numeros pares são: {pares}")
print(f"Quantidade de numeros pares são: {impares}")

maior_20 = 0 
menor_10 = 0 
for i in numeros:
    if i > 20:
        maior_20 +=1
    elif i < 10: 
        menor_10 += 1
print(f"Numeros maiores que 20: {maior_20}")
print(f"Numeros maiores que 10: {menor_10}")
