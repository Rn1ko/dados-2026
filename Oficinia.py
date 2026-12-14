clientes = []
servicos = []
veiculos = []

def limpar_tela():
    import os
    import time
    time.sleep(5)
    os.system("cls" if os.name == "nt" else "clear")

def cadastro_cliente():
    print()

def cadastro_servico():
    print()

def cadastro_veiculo():
    print()

def listar_servicos(servicos):
    busca_carro = input("Digite a placa do carro sem o ' - ' : ").upper()
    placa_consta = False
    for i in servicos:
        if i["placa"].upper() == busca_carro:
            placa_consta = True 
            break
    if placa_consta == True:
        print("\n----- DADOS DO VEICULO ------")
        for c,v in cadastro_servico.items():
            print(f"{c}: {v}")
    else:
        print("Placa não encontrada!")
       
def listar_veiculos():

    print()

def finalizar_servico(servicos, faturamento):
    busca_codigo = input("Digite o código do serviço: ").strip().upper()
    servico_encontrado = None

    # 1. Busca o serviço pelo código na lista de dicionários
    for servico in servicos:
        if str(servico["codigo"]).strip().upper() == busca_codigo:
            servico_encontrado = servico
            break

    # 2. Se não achar o código
    if not servico_encontrado:
        print("Serviço não encontrado!")
        return faturamento

    # 3. Pega o status e verifica se está em andamento
    status = servico_encontrado["status"].strip().lower()

    if status == "em andamento":
        data_encerramento = input("Digite a data de encerramento (ex: DD/MM/AAAA): ").strip()
        servico_encontrado["status"] = "Finalizado"
        servico_encontrado["data_conclusao"] = data_encerramento
        faturamento += servico_encontrado["valor"]

        print("\nServiço concluído com sucesso!")
        print(f"Código: {servico_encontrado['codigo']} | Placa: {servico_encontrado['placa']}")
        print(f"Data de encerramento: {servico_encontrado['data_conclusao']}")
        print(f"Faturamento atual: R$ {faturamento:.2f}")
    else:
        print("Serviço já finalizado!")

    return faturamento

def faturamento():
    print()

def importar_cliente():
    print()

def exportar_cliente():
    print()

def main():
    opcao = 0
    while True:
        print("========================================")
        print("     OFICINA MECÂNICA")
        print("========================================")
        print("1 - Cadastro de Cliente")
        print("2 - Cadastro de Veículo")
        print("3 - Registrar Serviço")
        print("4 - Listar Veículos")
        print("5 - Consultar Serviços")
        print("6 - Finalizar Serviço")
        print("7 - Faturamento")
        print("0 - Sair do programa")
        print("========================================")
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            limpar_tela()
        elif opcao == '2':
            limpar_tela()
        elif opcao == '3':
            limpar_tela()
        elif opcao == '4':
            limpar_tela()
        elif opcao == '5':
             limpar_tela()
        elif opcao == '6':
            limpar_tela()
        elif opcao == '7':
            limpar_tela()
        elif opcao == '0':
            limpar_tela()
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()