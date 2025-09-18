#Faça um programa que receba três notas, calcule e mostre a média ponderada dessas notas,
# considerando peso 3 para a primeira nota,peso 2 para a segunda nota e peso 5 para a terceira nota.

n1=float(input("informe a nota neste campo:"))
n2=float(input("informe a nota neste campo:"))
n3=float(input("informe a nota neste campo:"))


p1=3
p2=2
p3=5

mp=(n1*p1+n2*p2+n3*p3)/(p1+p2+p3)

print(mp)