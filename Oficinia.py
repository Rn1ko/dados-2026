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

def listar_servicos():
    cadastro_servico(servicos)
    busca_carro = input("Digite a placa do carro sem o ' - ' : ").upper()
    placa_consta = False
    for i in servicos:
        if i["placa"] == busca_carro.upper():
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

def finalizar_servico():
  
        
        
        #alterar o status para finalizado 
    # // verificar se realmente está em andamento
    #Finalizar:
    #registar data da conclusão
    #atualizar o faturamento
    #exibir msg de concluito
    # // garantir que não seja possivel concluir ao concluido
    print()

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