import csv
# com o r não precisa ficar duplicando a barra 
with open(r'\curso\alunos.csv','r',encoding='utf-8',newline='') as arquivo: # mudar a pagina para a verdadeira
    leitor = csv.DictReader(arquivo)
for aluno in leitor:
    print(aluno['nome'],aluno['nota'])


import csv

with open(r'\curso\alunos.csv','r',encoding='utf-8',newline='') as arquivo:
    leitor = csv.DictReader(arquivo)
    for aluno in leitor:
        print(aluno['nome'],aluno['nota'])