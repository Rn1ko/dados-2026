"""
funcionarios = (
    ("Ana",5000),
    ("Cristina",9000),
    ("Arthur", 3500)
)

for f in funcionarios:
    salario_total - salario_total +f[1]
print(salario_total)

 #   print(f)
    #  print(f[1])

#Mostrar o total geral pago aos funcionarios

  #  total_pago +=(f[1])

#print(total_pago)

"""

funcionarios = (
    ("Ana", 5000),
    ("Cristina", 9000),
    ("Arthur", 3500)
)

total = sum(f[1] for f in funcionarios)

print(f'Total pago aos funcionários: R$ {total:.2f}')