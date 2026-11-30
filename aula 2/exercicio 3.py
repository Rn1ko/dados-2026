"""
5) Uma empresa paga R$10.00 por hora normal trabalhada e R$ 15.00 por hora extra. 

Escreva um algoritmo que leia o total de horas normais trabalhadas e o total de horas extras 
trabalhada por um empregado em um ano e calcule o salário anual deste trabalhador. 
Exemplo : Entrada :  Digite o número de horas trabalhadas no ano : 1760 
	           Digite o número de horas extras trabalhadas no ano : 400 
                 Saída :    Seu salário anual é de : R$ 23600


horas normais = float
horas extras = float
normais trabalhadas int
extras trabalhadas int
salario anual = double

salario = (horas normais * 10) + (horas extras * 15)
"""
horas_normais = 10.00
horas_extras = 15.00
normais_trabalhadas = float(input("Digite o número de horas normais trabalhadas no ano: "))
extras_trabalhadas = float(input("Digite o número de horas extras trabalhadas no ano: "))
#salario_anual = (normais_trabalhadas * horas_normais) + (extras_trabalhadas * horas_extras)

#print(f"Seu salário anual é de: R$ {salario_anual:.2f}")

print(f"Seu salário é de: R$ {((normais_trabalhadas * horas_normais)+ (extras_trabalhadas * horas_extras)):.2f} ")