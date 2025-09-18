#Criar um algoritmo que leia os limites inferior e superior de um intervalo e 
#imprima todos os números pares no intervalo aberto e seu somatório. 
#Suponha que os dados digitados são para um intervalo crescente,
#ou seja, o primeiro valor é limit_inf que o segundo. 

# limit_sup=0
# limit_inf=0
# pares_soma=0
# pares=0


# for i in range(0,6):

#     n=int(input("informe o numero:"))

#     if n > limit_sup:
#         limit_sup= n

#     if n < limit_inf:
#         limit_inf=n

# print(("-" * 30))
# print((f"limite superior numero:{limit_sup}"))
# print((f"limite inferior numero:{limit_inf}"))
pares_soma = 0
# Passo 1: Captura dos limites do intervalo
# Usamos int() para converter a entrada de texto do usuário em números inteiros,
# porque input() sempre retorna uma string.

limite_inferior = int(input("Por favor, digite o limite inferior do intervalo: "))
limite_superior = int(input("Agora, digite o limite superior do intervalo: "))

# Passo 2: Inicialização da variável para a soma
# O 'pares_soma' começa em zero, pois é o ponto de partida da nossa contagem.
# É uma variável acumuladora, que vai "acumulando" os valores a cada passo.

# Passo 3: O laço de repetição
# Usamos o laço 'for' com a função range() para percorrer cada número do intervalo.
# O +1 é crucial porque range() não inclui o último número por padrão, então para
# garantirmos que o limite superior seja incluído, precisamos estender o intervalo.
# A gente chama isso de desvio condicional, que é a capacidade de controlar
# o fluxo do programa. [cite: 23, 22]
for n in range(limite_inferior, limite_superior + 1):
    # Passo 4: A verificação condicional
    # Se um número é divisível por 2 e o resto é zero, ele é par.
    # Usamos o operador de módulo (%) para encontrar o resto da divisão.
    # Essa é uma estrutura condicional simples, que executa instruções somente se
    # a condição for verdadeira. [cite: 73]
    if n % 2 == 0:
        # Passo 5: Imprimir e somar
        # Se a condição acima for verdadeira, a gente imprime o número...
        print(n)
        # ...e adiciona o número à nossa variável acumuladora.
        pares_soma += n

print("-" * 30)
print(f"A soma de todos os números pares no intervalo é: {pares_soma}")






        
    
    