nome = input("Digite seu nome: ")
idade = int( input("Digite sua idade: "))
altura = float (input("Digite a sua altura: "))

print(f"{nome} tem {idade} anos de idade")
print(type(nome), type(idade), type (altura))

print("O nome do aluno é %s, ele tem a idade %d e a altura de %.2f"% (nome,idade,altura))