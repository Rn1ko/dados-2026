try:
    numero = int(input('Digite um número:'))
    print(60/numero) #caso digite 0 o código é abortado caindo na except:
    print("Continuação de programa...")
except ZeroDivisionError: # Erro de divisão por zer
   print('Não é possível dividir número por zero!')
except ValueError: # 
    print("Caracteres inválidos na entrada de dados!")
except Exception: # Serve com qualquer erro
    print("Ocorreu um erro inesperado!")
print("Fim de programa!")