#Escreva um algoritmo que receba 15 números e imprima quantos números maiores que 30 foram digitados. 

cont=0

for n in range (15):
    n=int(input("digite os numeros:"))
    
    if n > 30:
        cont+=1
    else:
        continue

print(f"Essa é a quantia de numeros maiores que 30: ({cont})")


#Escreva um algoritmo que receba 15 números e
#imprima quantos números maiores que 30 foram digitados e quais numeros são eles. 
######################################################################################################     
# Inicializamos a variável de contagem.
# Ela vai contar quantos números são maiores que 30.
contador = 0

# Inicializamos uma lista vazia para armazenar os números que atendem à condição.
# Pense nela como uma caixa vazia, pronta para ser preenchida.
numeros_maiores_que_30 = []

# O laço 'for' se repete 15 vezes.
# O underscore '_' é uma convenção comum em Python para indicar que
# não vamos usar a variável de iteração (o 'n' que você usou antes)
# dentro do laço.
for _ in range(15):
    # A cada repetição, solicitamos um número ao usuário.
    # Usamos int() para garantir que a entrada seja um número inteiro.
    numero = int(input("Digite um número: "))

    # Verificamos se o número digitado é maior que 30.
    if numero > 30:
        # Se for, incrementamos o nosso contador.
        contador += 1
        # E, além de contar, adicionamos o número à nossa lista.
        # O método .append() adiciona um item ao final da lista.
        numeros_maiores_que_30.append(numero)

print("-" * 30)

# Verificamos se algum número foi maior que 30.
if contador > 0:
    # Se sim, mostramos a quantidade...
    print(f"Foram digitados {contador} números maiores que 30.")
    # ... e depois a lista de números que encontramos!
    print(f"Os números são: {numeros_maiores_que_30}")
else:
    # Se o contador for zero, significa que não encontramos nenhum número.
    print("Nenhum número maior que 30 foi digitado.")