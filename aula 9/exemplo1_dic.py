aluno = {
    "nome":"Antônio",
    "idade": 25,
    "curso": "Programação"
}
aluno["curso"] = "Programação em Python"
aluno["Peso"] = 80
aluno["ativo"] = True

aluno.update({'bairro': 'Centro', 'uf': 'RJ'})

# print(aluno.get('nome'))

#Criando um dicionario vazio

aluno2 = {}

aluno2['nome'] = input("Digite o seu nome: ")
aluno2['idade'] = int(input("Digite a idade: "))
aluno2['curso'] = input("Digite o curso: ")

print(aluno2)

# print(aluno) ## vai imprimir tudo
# print(aluno['idade']) ## o [] é para imprimir algo expecifico

#for a in aluno.values(): ## usando values 
#    print(f'{a}')

#for valor in aluno.items():
#   print(valor)

# for nome, curso in aluno.items(): ## usando items
#    print(nome, curso)
