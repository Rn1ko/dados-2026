"""
1)Na lista abaixo retire os espaços e transforme em maiúsculo
produtos = ['Fogão',' Geladeira','Kindle','Som']

"""

# .strip() para remover espaços em branco
# .upper() para deixar tudo maiúsculo

produtos = ['Fogão',' Geladeira','Kindle','Som']

for i in range(4):
   produto = produtos.upper(i)

print(produto)

# Corrigir (Não funciona)