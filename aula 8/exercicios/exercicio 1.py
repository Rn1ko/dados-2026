"""
1)Crie um programa em Python que solicite ao usuário que digite uma temperatura em graus Celsius.
O programa deverá validar os dados digitados e apresentar mensagens diferentes conforme as condições abaixo.

Tratamento das exceptions
O programa deve aceitar apenas números inteiros.
    Se o usuário digitar uma temperatura menor que -50, deverá apresentar um erro.
    Se o usuário digitar uma temperatura maior que 60, deverá apresentar um erro.
    Se o usuário digitar letras ou caracteres inválidos, deverá apresentar uma mensagem informando que  somente números são permitidos.
Se a temperatura estiver entre -50 e 60, deverá exibir: "Temperatura válida!".
Utilize raise para lançar uma exceção quando a temperatura estiver fora dos limites permitidos.
Utilize try/except para tratar os erros.
"""
try:
    temperatura = int(input("Digite um valor para temperatura: "))
    if temperatura < -50 or temperatura > 60:
        raise ValueError(f"Temperatura {temperatura}° inválida. O intervalo é entre -50° e 60°.")
    print("Temperatura válida!")
except ValueError as erro:
    if "invalid literal for int()" in str(erro):
        print("Somente números deverão ser usados para temperatura.")
    else:
        print("Erro: ", erro)   