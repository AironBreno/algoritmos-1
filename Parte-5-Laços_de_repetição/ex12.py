#Escreva um algoritmo que leia 20 números e imprima a soma dos positivos e o total de números negativos. 

soma_posit=0
total_neg=0

for n in range (5):
    n=int(input("informe os numeros:"))
    
    if n > 0:
      soma_posit+=n
    if n < 0:
       total_neg+=1 


print(f"a quantia total dos numeros somados é {soma_posit} e o total de numeros negativos é {total_neg}")

