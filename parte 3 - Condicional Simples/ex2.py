#Faça um programa que leia três valores inteiros fornecidos pelo usuário
#e exiba o maior e o menor dos valores lidos. Supor que não sejam iguais.

v1=int(input("informe um valor:"))
v2=int(input("informe um valor:"))
v3=int(input("informe um valor:"))



if v1 > v2 and v1 > v3:
    print("O maior valor é v1:", v1)
elif v2 > v1 and v2 > v3:
    print("O maior valor é v2:", v2)
elif v3 > v2 and v3 > v1:
    print("O maior valor é v3:", v3)

if v1 < v2 and v1 < v3:
    print("O menor valor é v1:", v1)
elif v2 < v1 and v2 < v3:
    print("O menor valor é v2:", v2)
elif v3 < v2 and v3 < v1:
    print("O menor valor é v3:", v3)

#if v1 > v2 and v1 > v3:
#    print("O maior valor é v1:", v1)
#elif v2 > v1 and v2 > v3:
#    print("O maior valor é v2:", v2)
#else: 
#    print("O maior valor é v3:", v3)
    
#if v1 < v2 and v1 < v3:
#    print("O menor valor é v1:", v1)
#elif v2 < v1 and v2 < v3:
#    print("O menor valor é v2:", v2)
#else:
#    print("O menor valor é v3:", v3)



    
