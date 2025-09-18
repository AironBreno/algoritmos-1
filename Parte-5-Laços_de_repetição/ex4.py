#Escreva um algoritmo que leia dez números do usuário e imprima a metade de cada número. 

for i in range (1,11):
    i=+(i/2)
    print(i)

# Laço para ler 10 números
for i in range(10):
    # Solicita um número ao usuário
    numero = float(input(f"Digite o {i+1}º número: "))
    
    # Calcula a metade do número
    metade = numero / 2
    
    # Imprime o resultado
    print(f"A metade de {numero} é {metade}")

####################################################################################################
cont=0


while cont < 10:

    n=int(input(f"digite {cont+1} numero:"))
    
    meta=n/2

    cont+=1

    print(f"digite {meta} numero:")

########
    # Inicializamos o contador para saber quantos números já lemos
contador = 0

# O loop vai continuar enquanto o contador for menor que 10
# Isso garante que vamos ler exatamente 10 números
while contador < 10:
    # A variável 'numero' recebe o valor digitado pelo usuário
    # A função float() é usada para permitir números com casas decimais (como 7.5)
    numero = float(input(f"Digite o {contador + 1}º número: "))
    
    # Calculamos a metade do número
    metade = numero / 2
    
    # Imprimimos o resultado de forma clara
    print(f"A metade de {numero} é {metade}\n")
    
    # Incrementamos o contador. ESSA É A CHAVE!
    # A cada volta do loop, o contador aumenta, nos aproximando da condição de parada
    contador += 1

# Mensagem final para indicar que o programa terminou
print("Pronto! As metades dos 10 números foram calculadas.")