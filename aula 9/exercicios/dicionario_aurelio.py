"""
2)Crie um programa em Python utilizando um dicionário abaixo para armazenar os livros, seus autores e os anos de publicação.

biblioteca = {
    "Use a Cabeça Java": {
        "autor": "Kathy Sierra",
        "ano": 2002,
        "status": "Disponível"
    },
    "O Pequeno Príncipe": {
        "autor": "Antoine de Saint-Exupéry",
        "ano": 1943,
        "status": "Disponível"
    },
    "A Culpa é das Estrelas": {
        "autor": "John Green",
        "ano": 2012,
        "status": "Disponível"
    },
    "1984": {
        "autor": "George Orwell",
        "ano": 1949,
        "status": "Disponível"
    },
    "Extraordinário": {
        "autor": "R. J. Palacio",
        "ano": 2012,
        "status": "Disponível"
    }
}

O programa deverá:

Exibir todos os livros cadastrados e suas informações.
Permitir pesquisar um livro pelo título.
Permitir cadastrar um novo livro.
Permitir alterar o autor de um livro cadastrado.
Permitir excluir um livro do dicionário.
Exibir a quantidade total de livros cadastrados.
"""

biblioteca = {
    "Use a Cabeça Java": {
        "autor": "Kathy Sierra",
        "ano": 2002,
        "status": "Disponível"
    },
    "O Pequeno Príncipe": {
        "autor": "Antoine de Saint-Exupéry",
        "ano": 1943,
        "status": "Disponível"
    },
    "A Culpa é das Estrelas": {
        "autor": "John Green",
        "ano": 2012,
        "status": "Disponível"
    },
    "1984": {
        "autor": "George Orwell",
        "ano": 1949,
        "status": "Disponível"
    },
    "Extraordinário": {
        "autor": "R. J. Palacio",
        "ano": 2012,
        "status": "Disponível"
    }
}


# Exibir todos os livros cadastrados e suas informações.

for c, v in biblioteca.items():
    print(f"{c}: {v}")