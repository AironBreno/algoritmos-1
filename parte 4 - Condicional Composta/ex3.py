#O custo ao consumidor de um carro novo é a soma do preço de fábrica
#com o percentual de lucro do distribuidor e dos impostos aplicados ao preço de fábrica.
#Faça um programa que receba o preço de fábrica de um veículo,
# o percentual de lucro do distribuidor e o percentual de impostos, calcule e mostre:
#   O valor correspondente ao lucro do distribuidor;
#   O valor correspondente aos impostos;
#   O preço final do veículo;

v_fabrica=float(input("informe o preço de fabrica do carro:"))

p_distri=float(input("informe o percentual de lucro do distribuidor:"))

p_impostos=float(input("informe o percentual de imposto:"))

p_distri=v_fabrica*(p_distri/100)

p_impostos=v_fabrica*(p_impostos/100)
 
v_total=(v_fabrica + p_distri + p_impostos)

print(f"O valor correspondente ao lucro do distribuidor é de:{p_distri:.2f} R$")

print(f"O valor correspondente ao imposto é de:{p_impostos:.2f}R$")

print(f"O valor total do carro com impostos e lucro do distribuidor é de:{v_total:.2f}R$")


