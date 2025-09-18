# #Criar um algoritmo que imprima todos os números de 1 até 10, e a média geral todos eles (intervalo fechado). 
# media=0
# soma=0

# for i in range(1,11):
    
#     print(i)

#     soma=soma+i
    
# media=soma/10

# print(soma)

# print(media)


# Inicializa a variável para armazenar a soma dos números.
soma = 0

# O loop 'for' vai percorrer todos os números de 1 até 10.
# A função range(1, 11) inclui o 1 e exclui o 11,
# garantindo que o intervalo fechado [1, 10] seja respeitado.
for i in range(1, 11):
    # Imprime o número atual.
    print(i)
    
    # Adiciona o número atual (i) à variável 'soma'.
    
    
    soma = soma + i

# Fora do loop, imprime o resultado final da soma.
# Isso só acontece depois que todos os números foram somados.


# Calcula a média geral.
# A média é a soma total dividida pela quantidade de números (10).
media = soma / 10

# Imprime a média final.
print(f"A média geral é: {media}")
print(f"A soma de todos os números de 1 a 10 é: {soma}")



# ################
# #com while

# #Criar um algoritmo que imprima todos os números de 1 até 10, e a média geral todos eles (intervalo fechado). 
# media=0
# soma=0
# i=1

# while i <= 10:
#     print(i)

#     soma=soma+i

#     i += 1



# media=soma/10

# print(soma)

# print(media)



# # A variável que vai guardar a nossa soma deve começar do zero.
# soma = 0

# # Inicializamos nosso contador para começar a partir de 1.
# i = 1

# # O loop 'while' continua executando enquanto a condição for verdadeira.
# while i <= 10:
#     # Imprimimos o número atual.
#     print(i)
    
#     # Adicionamos o número atual à nossa variável de soma.
#     soma = soma + i
    
#     # E o passo mais importante: atualizamos nosso contador
#     # para a próxima iteração.
#     i += 1

# # Após o loop terminar, calculamos a média.
# media = soma / 10

# # Por fim, exibimos os resultados na tela.
# print(f"A soma de todos os números de 1 a 10 é: {soma}")
# print(f"A média geral é: {media}")
# print(media)
