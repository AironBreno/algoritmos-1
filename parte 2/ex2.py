#Elabore um algoritmo que leia o nome e o ano de nascimento de uma pessoa e 
#mostre qual é a sua idade atual. 

nome=(input("informe o nome:"))

dt_nasc=int(input("informe a data de nascimento:"))

ano_atual=int(input("informe o ano :"))


idade_atual=ano_atual-dt_nasc

print(idade_atual,"anos")