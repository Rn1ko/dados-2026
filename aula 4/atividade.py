nome = input("Nome do Cliente:")
saldo = float(input("Digite o saldo do Cliente:"))
saque = float(input("Digite o valor do saque:"))

if saque <= 0:
    print("Valor de saque inválido")
elif saque > saldo:
    print("Valor insuficiente para realizar o saque!")
else:
    saldo -= saque  # saldo = saldo - saque
    print(f"Saque realizado com sucesso. \n seu saldo atual é  R${saldo:.2f}")