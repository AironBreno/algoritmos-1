#Uma padaria vende uma certa quantidade de pães franceses e uma quantidade de broas a cada dia.
# Cada pão custa R$ 0,50 e a broa custa R$ 1,50. Ao final do dia, o dono quer saber quanto 
# arrecadou com a venda dos pães e broas (juntos),
#  e quanto deve guardar numa conta de poupança (10% do total arrecadado). 
# Faça um algoritmo para ler as quantidades de pães e de broas, e depois calcular os dados solicitados.

qt_paes=int(input("coloque a quantidade de paes:"))
qt_broas=int(input("coloque a quantidade de broas:"))

paes=qt_paes*0.50
broas=qt_broas*1.50


qt_total= broas +  paes

poupanca=qt_total * (10 / 100)

print(qt_total)

print(poupanca)
