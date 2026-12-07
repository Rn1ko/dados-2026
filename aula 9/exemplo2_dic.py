usuarios = {
    "usuario_01":{
        "notas":"Carlos",
        "contato":{"email":"carlos@gmail.com","cidade": "Petropolis"},
        "notas":[9.5, 10.0, 9.0],
    },
    "usuario_02":{
    "notas":"Adriana",
    "contato":{"email":"adriana@gmail.com","cidade": "Rio de Janeiro"},
    "notas":[5.5,8.0,9.0],
    },
}
"""
print(usuarios["usuario_02"]["contato"]["email"])
print(usuarios.get("usuario_01").get("contato"))

usuarios["usuario_01"]["notas"].append(8.0)
print(usuarios["usuario_01"])

"""

print(usuarios.get("usuario_01").get("telefone","não existe telefone no dicionário")) # exemplo de quando não tem uma informação o que pode fazer