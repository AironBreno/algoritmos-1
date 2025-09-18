#Faça um programa que leia o nome de um aluno e duas notas, 
#calcule e mostre a média ponderada dessas notas,
#considerando peso 2 para a primeira nota e peso 3 para a segunda nota

nome=(input("informe o nome:"))

n1=float(input("informe a nota 1:"))

n2=float(input("informe a nota 2:"))

p2=2

p3=3

prova1=n1*p2

prova2=n2*p3

prova_total=prova1+prova2

peso_total=p2+p3

media_ponderada=prova_total/peso_total

#(n1 * p1 + n2 * p2) / (p1 + p2)

print(media_ponderada)


