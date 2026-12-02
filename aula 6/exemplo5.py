numeros = [10,20,50,100,80,50,90]
#           0  1  2  3  4  5  6
print(numeros)
# O [:] ele vai imprimir tudo da lista
# [3:] ele vai a partir na posição 3
# [:3] vai até a posição 3
print(numeros[3:]) 
print(numeros[:3])
print(numeros[0:7:2]) # 0 - inicio, 7 - fim, 2 - passo (pula)
print(numeros[::-1]) # -1 inverte a lista
print(numeros[::2]) # pula de 2 em 2
print(numeros[1:0:-2])
