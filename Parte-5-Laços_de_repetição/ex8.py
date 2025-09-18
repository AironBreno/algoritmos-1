#Criar um algoritmo que leia dez números inteiros e imprima o maior e o menor número. 
n=int(input("informe o numero:"))

maior=n
menor=n

for i in range(2,6):
    n=int(input("informe o numero:"))
    

    if n > maior:
        maior= n

    if n < menor:
        menor=n


print(("-" * 30))
print((f"maior numero:{maior}"))
print((f"menor numero:{menor}"))






# 1. Leitura do primeiro número para iniciar as variáveis de controle
#print("Vamos começar! Digite 10 números inteiros.")
#numero = int(input("Digite o 1º número: "))

#maior_numero = numero
#menor_numero = numero

# 2. Laço de repetição para ler os 9 números restantes e fazer as comparações
#for i in range(2, 11):
#    numero = int(input(f"Digite o {i}º número: "))

    # Comparações dentro do loop, para cada novo número lido
#    if numero > maior_numero:
#        maior_numero = numero

#    if numero < menor_numero:
#        menor_numero = numero

# 3. Impressão dos resultados finais
#print("-" * 30)
#print(f"O maior número digitado foi: {maior_numero}")
#print(f"O menor número digitado foi: {menor_numero}")