texto = input("Digite a palavra!")
texto_invertido = ""

for i in texto:
    texto_invertido = i + texto_invertido
    print(texto_invertido)

if texto == texto_invertido:
    print("É um palídromo")
else:
    print("Não é um palídromo")