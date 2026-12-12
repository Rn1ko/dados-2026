import os
import json
lista_arquivos = os.listdir('\\Users\\Ramom\\Documents\\Residencia Serratec\\Dados\\Aulas-Python\\aula12\\curso')
print(lista_arquivos)
texto = '{"nome": "Roni", "curso": "Programação"}'
aluno = json.loads(texto)
print(aluno)