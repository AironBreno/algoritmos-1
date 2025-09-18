#Escreva um algoritmo que receba cinco números do usuário e imprima o cubo de cada número. 

for i in range(5):

    n=int(input("informe o valores:"))

    n=n**3

    print(n)

for i in range(5):
    # Pede o número ao usuário
    n = int(input("Informe um valor: "))

    # Calcula o cubo do número
    n_cubo = n ** 3

    # Imprime o resultado
    print(f"O cubo de {n} é {n_cubo}")

