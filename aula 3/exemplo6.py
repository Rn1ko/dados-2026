hora = int(input("Digite a hora (0 a 23): "))

#SE A HORA ESTIVER ENTRE 8 E 12 
#HORARIO COMERCIAL
#SE A HORA ESTIVER ENTRE 13 E 14
#HORARIO DE ALMOÇO
if hora <0 or hora > 23:
    print("Hora inválida")
elif hora >= 8 and hora <= 12:
    print("Horário comercial")
elif hora >= 13 and hora <= 14:
    print("Horário de almoço")
elif hora >= 15 and hora <= 18:
    print("Horário comercial")

else:
    print("Fora do horário comercial")


"""

# EXEMPLO DE OR E NOT 
    a=1 
    b=2
    c = not (a < 1 or b<2 or a==1)
    print(c)


"""