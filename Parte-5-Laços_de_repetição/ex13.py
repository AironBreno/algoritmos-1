#Escreva um algoritmo, que leia um conjunto de 10 fichas, cada uma contendo, a altura e o código do sexo de uma pessoa (código = 1 se for masculino e 2 se for feminino), e calcule e imprima: 
# *  a maior e a menor altura da turma; 
# *  a média de altura das mulheres; 
# *  a média de altura da turma.



# altura=float(input("informe a sua altura:"))
# cod=int(input("informe o seu codigo:"))

# maior=altura
# menor=altura


# cont_mu=0
# soma_alt_turm=0
# soma_alt_mu=0
# med_turma=0
# med_alt_mu=0


# for n in range(5):

      
    
#     altura=float(input("informe a sua altura:"))
#     cod=int(input("informe o seu codigo:"))

#     if altura > maior:
#         maior= altura

#     if altura < menor:
#         menor=altura  


#     soma_alt_turm+=altura 

 
#     if cod == 1:
#         print("masculino")
#     if cod == 2:
#         soma_alt_mu+=altura
#         cont_mu+=1
#         print("feminino")
#     if cont_mu > 0:
#         med_alt_mu=soma_alt_mu/cont_mu



# med_alt_mu=soma_alt_mu/cont_mu

# med_turma=soma_alt_turm/5

        

# print(("-" * 30))
# print((f"mais alto:{maior}"))
# print((f"mais baixo:{menor}"))
# print(f" a media da altura turma é {med_turma}")
# print(f" a media das altura da mulheres {med_alt_mu}")


########################################################

#Escreva um algoritmo, que leia um conjunto de 10 fichas, cada uma contendo, a altura e o código do sexo de uma pessoa (código = 1 se for masculino e 2 se for feminino), e calcule e imprima: 
# *  a maior e a menor altura da turma; 
# *  a média de altura das mulheres; 
# *  a média de altura da turma.


# Passo 1: Leitura da primeira ficha e inicialização das variáveis
# Lemos a primeira altura e sexo para inicializar as variáveis
altura = float(input("Informe a altura da 1ª pessoa: "))
cod = int(input("Informe o código do sexo da 1ª pessoa (1=Masculino, 2=Feminino): "))

# As variáveis 'maior' e 'menor' são inicializadas com a primeira altura lida.
# Isso garante que a comparação funcione corretamente.
maior = altura
menor = altura

# As variáveis de soma e contagem são inicializadas em zero.
soma_alt_turm = 0
soma_alt_mu = 0
cont_mu = 0

# Passo 2: Adicionamos a primeira pessoa aos cálculos
# A altura da primeira pessoa é somada à soma total da turma.
soma_alt_turm += altura
# Se o sexo da primeira pessoa for feminino, a altura dela é somada e o contador é incrementado.
if cod == 2:
    soma_alt_mu += altura
    cont_mu += 1

# Passo 3: O laço de repetição para as 9 fichas restantes
# Usamos 'range(9)' para o laço rodar 9 vezes, completando o total de 10 pessoas.
# O 'range(2, 11)' também funcionaria bem.
for i in range(9):
    # As entradas de dados são feitas dentro do laço.
    # Usamos o 'i+2' apenas para deixar a mensagem mais amigável.
    altura = float(input(f"Informe a altura da {i+2}ª pessoa: "))
    cod = int(input(f"Informe o código do sexo da {i+2}ª pessoa: "))

    # Lógica de maior e menor altura.
    # Essas comparações são feitas a cada nova altura lida.
    if altura > maior:
        maior = altura
    if altura < menor:
        menor = altura

    # Lógica de soma e contagem para as médias.
    # A altura de cada pessoa é adicionada à soma total da turma.
    soma_alt_turm += altura
    # A altura e a contagem das mulheres são feitas apenas se o sexo for feminino.
    if cod == 2:
        soma_alt_mu += altura
        cont_mu += 1

# Passo 4: O cálculo e a impressão dos resultados finais
# As médias só podem ser calculadas depois que o laço terminar e todas as somas
# e contagens estiverem completas.
print("-" * 30)
# A média da turma é a soma total das alturas dividida pelo número total de pessoas (10).
med_turma = soma_alt_turm / 10

# Usamos um 'if' para evitar o erro de divisão por zero caso nenhuma mulher seja informada.
if cont_mu > 0:
    med_alt_mu = soma_alt_mu / cont_mu
else:
    med_alt_mu = 0 # ou você pode imprimir uma mensagem de aviso

print(f"Maior altura da turma: {maior:.2f}m")
print(f"Menor altura da turma: {menor:.2f}m")
print(f"Média de altura da turma: {med_turma:.2f}m")
print(f"Média de altura das mulheres: {med_alt_mu:.2f}m")


