#Escreva um programa que pergunte a que velocidade do carro de um usuário.
#Caso o valor informado seja maior que 80km/h,
#  exiba uma mensagem dizendo que o usuário foi multado. 
# Neste caso, exiba o valor da multa , cobrando R$ 5,00 por Km acima dos 80 km/h

vel_carro=int(input("informe a velocidade do carro:"))



if vel_carro > 80:
     
    km_acima=vel_carro - 80

    multa=km_acima*5

    print(f"Você foi multado! Sua velocidade de {vel_carro} km/h ultrapassou o limite de 80 km/h.")
    print(f"O valor da multa é de R${multa:.2f}.")
else:
   print(f"Parabéns! Sua velocidade de {vel_carro} km/h está dentro do limite de 80 km/h.")

