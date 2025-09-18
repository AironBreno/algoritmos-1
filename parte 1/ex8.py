#Um restaurante a quilo cobra R$45,00 o Kg de refeição. 
# Escreva um algoritmo que leia o peso do prato montado pelo cliente (em quilos) 
# e imprima o valor a pagar. Lembre-se que deve ser informado o peso do prato (tara),
#  para que seja descontado do peso total.

prato_cliente=float(input("informe o peso do montante do cliente que o cliente  pediu:"))

peso_prato=float(input("coloque o peso do prato:"))

refeição=45.0

val_paga=(prato_cliente - peso_prato) *refeição

print(val_paga)