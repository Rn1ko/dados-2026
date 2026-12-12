quartos = [{} for _ in range(20)]
total_internacoes = 0
total_pediatrias = 0
total_consultas = 0
lista_consultas = []
lista_internacoes = []

def limpar_tela():
    import os
    import time
    time.sleep(5)
    os.system("cls" if os.name == "nt" else "clear")

def internacao(): 
    global total_internacoes
    
    nome = input("Digite o nome do paciente: ").upper()
    telefone = int(input("Digite o telefone do paciente: "))
    data = input("Digite a data de entrada do paciente: ")

    listar_quartos(quartos)

    internacao = int(input("Digite o numero do quarto para internação: "))

    while True:
        if verifica_quarto(internacao, quartos):
            quartos[internacao - 1] = {"nome": nome, "telefone": telefone, "data": data}
            total_internacoes += 1
            break 
        else:
            listar_quartos(quartos)
            internacao = int(input("Quarto ocupado favor digitar um quarto livre!: "))

def verifica_quarto(quarto, quartos):
    try:
        if not quartos[quarto - 1]:
            return True
        else:
            return False
    except IndexError:
        print("Número do quarto inválido.")

def preencher_paciente_consulta():
    nome = input("Nome do paciente: ")
    while nome.strip() == "":
        print("O nome não pode ficar vazio! Preencha novamente")
        nome = input("Nome do paciente: ")
    telefone = input("Telefone: ")
    data = input("Data da consulta: ")
    especialidade = input("Especialidade: ")
    paciente = {
        "nome": nome,
        "telefone": telefone,
        "data": data,
        "especialidade": especialidade
    }
    return paciente

def consulta():
    global total_consultas
    global total_pediatrias
    paciente = preencher_paciente_consulta()
    if paciente["especialidade"].strip().lower() == "pediatria":
        valor = 150.00
        total_pediatrias += 1
    else:
        valor = 120.00
        total_consultas += 1
    paciente["valor"] = valor

    lista_consultas.append(paciente)

    print("\nConsulta cadastrada com sucesso!")
    print(f"Paciente: {paciente['nome']}")
    print(f"Especialidade: {paciente['especialidade']}")
    print(f"Valor: R$ {valor:.2f}")

def alta(quartos_alta):
    numero_quarto_alta = 0
    indice_quarto_alta = 0
    alta_realizada = False

    try:
        numero_quarto_alta = int(input("Digite o número do quarto para alta (1 a 20): "))

        if numero_quarto_alta < 1 or numero_quarto_alta > len(quartos_alta):
            print("Número de quarto inválido! Digite um número entre 1 e 20.")
            return alta_realizada

        indice_quarto_alta = numero_quarto_alta - 1

        if not quartos_alta[indice_quarto_alta]:
            print(f"O quarto {numero_quarto_alta} já está livre.")
            return alta_realizada

        quartos_alta[indice_quarto_alta] = {}
        alta_realizada = True
        print(f"Alta realizada com sucesso! Quarto {numero_quarto_alta} liberado.")
        return alta_realizada

    except ValueError:
        print("Entrada inválida! Digite apenas um número inteiro entre 1 e 20.")
        return alta_realizada

def listar_quartos(quartos):
    ocp = 0
    for q in range(0, 20):
        if quartos[q]: ocp += 1
        print("Ocupado" if quartos[q] else "Livre", end=" ")
        if (q + 1) % 5 == 0:
            print()
    print(f"Há {ocp} quartos ocupados e {20 - ocp} livres.")

def faturamento():
    fat_con = total_consultas * 120 + total_pediatrias * 150
    fat_int = total_internacoes * 500
    fat_tot = fat_con + fat_int
    print(f"No total, o hospital faturou R${fat_tot},00.")
    print(f"{total_internacoes} internações, R${fat_int},00.")
    print(f"{total_consultas + total_pediatrias} consultas, R${fat_con},00.")

def main():
    opcao = 0
    while True:
        print("========================================")
        print("     HOSPITAL XPTO")
        print("========================================")
        print("1- Consulta Ambulatorial")
        print("2- Internação")
        print("3- Alta Hospitalar")
        print("4- Lista Quartos")
        print("5- Faturamento")
        print("6- Sair do Programa ")
        print("========================================")
        opcao = input("Escolha uma opção: ")

        match opcao:
            case '1':
                consulta()
                limpar_tela()
            case '2':
                internacao()
                limpar_tela()
            case '3':
                alta(quartos)
                limpar_tela()
            case '4':
                listar_quartos(quartos)
                limpar_tela()
            case '5':
                faturamento()
                limpar_tela()
            case '6':
                print("Saindo...")
                limpar_tela()
                break
            case _:
                print("Opção inválida.")
                limpar_tela()

main()