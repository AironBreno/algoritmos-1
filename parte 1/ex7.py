#Um motorista deseja colocar no seu tanque X reais de gasolina. 
#Escreva um algoritmo para ler o preço do litro da gasolina e o valor do pagamento,
# e exibir quantos litros ele conseguiu colocar no tanque.

qt_reais=float(input("escreva o valor dos reais que quer de gasolina:"))

preco_litro=float(input("Digite o preço do litro da gasolina: "))

litro= qt_reais/ preco_litro

print("valor pago:R$",qt_reais)

print("esse é o valor total pago:R$",preco_litro)

print("aqui esta o quantidade de litros que foram colocado:",litro)