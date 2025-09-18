#João recebeu seu salário e precisa pagar duas contas atrasadas.
#Em razão do atraso, ele deverá pagar multa de 2% sobre cada conta.
#Faça um programa que lê o valor do salário, das duas contas e calcule
#e mostre quanto restará do salário de João.


sal=float(input("informe o salario:"))

c1=float(input("informe o valor da conta1:"))
c2=float(input("informe o valor da conta2:"))


multac1=c1*0.02
multac2=c2*0.02

multa= (c1+ multac1) + (c2+multac2)

sal_multa= sal - multa

print(f"o salario do joão depois da multa é de :{sal_multa:.2f} R$")

print(f"o valor da multa é de :{multa}")