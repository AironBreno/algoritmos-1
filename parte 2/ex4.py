#A granja Frangotech possui um controle automatizado de cada frango da sua produção. 
# No pé direito do frango há um anel com um chip de identificação; 
# no pé esquerdo são dois anéis para indicar o tipo de alimento que ele deve consumir.
#  Sabendo que o anel com chip custa R$4,00 e o anel de alimento custa R$3,50 cada, 
# faça um algoritmo para calcular o gasto total da granja para marcar todos os seus frangos.

qt_chicken=int(input("informe a quantidade de frangos:"))

anel_chip=4.0

anel_food=3.50*2

gasto_anel_chip=qt_chicken * anel_chip

gasto_anel_food=qt_chicken * anel_food  

gasto_total=gasto_anel_chip + gasto_anel_food

print(gasto_total)