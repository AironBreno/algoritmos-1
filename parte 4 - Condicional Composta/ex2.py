#Faça um programa que receba o ano de nascimento de uma pessoa, calcule e mostre:
#   Se ele já tem idade para votar (16 anos ou mais);
#   E para conseguir carteira de habilitação (18 anos ou mais);


ano_nasc=int(input("informe seu ano de nascimento:"))

ano=int(input("informe o ano atual:"))

idade=ano - ano_nasc

if idade >= 18:
    print("Voce tem permissãoa para tirar carteira de habilitação")
else:
    print("Infelizmente não é possivel realizar essa ação")


if idade >= 16:
    print("Voce tem idade para bota")
else:
    print("Infelizmente não é possivel realizar essa ação")


print(idade)

# Este programa verifica se a pessoa pode votar e tirar a CNH com base no ano de nascimento.

# 1. Obtém as informações do usuário
ano_nasc = int(input("Informe o ano de seu nascimento: "))
ano = int(input("Informe o ano atual: "))

# 2. Calcula a idade
idade = ano - ano_nasc

# 3. Usa a estrutura if/elif/else para verificar as condições
if idade >= 18:
    # Se for maior ou igual a 18, pode fazer as duas coisas.
    print("Você tem idade para votar e tirar a carteira de habilitação!")
elif idade >= 16:
    # Se não for maior que 18, mas for maior ou igual a 16, só pode votar.
    print("Você já tem idade para votar, mas ainda não pode tirar a carteira de habilitação.")
else:
    # Se não se encaixa em nenhuma das condições anteriores, não pode fazer nada.
    print("Infelizmente, você ainda não pode votar nem tirar a carteira de habilitação.")

# 4. Mostra a idade calculada
print("Sua idade é:", idade, "anos.")
# Este programa verifica se a pessoa pode votar e tirar a CNH com base no ano de nascimento.

# 1. Obtém as informações do usuário
ano_nasc = int(input("Informe o ano de seu nascimento: "))
ano = int(input("Informe o ano atual: "))

# 2. Calcula a idade
idade = ano - ano_nasc

# 3. Usa a estrutura if/elif/else para verificar as condições
if idade >= 18:
    # Se for maior ou igual a 18, pode fazer as duas coisas.
    print("Você tem idade para votar e tirar a carteira de habilitação!")
elif idade >= 16:
    # Se não for maior que 18, mas for maior ou igual a 16, só pode votar.
    print("Você já tem idade para votar, mas ainda não pode tirar a carteira de habilitação.")
else:
    # Se não se encaixa em nenhuma das condições anteriores, não pode fazer nada.
    print("Infelizmente, você ainda não pode votar nem tirar a carteira de habilitação.")

# 4. Mostra a idade calculada
print("Sua idade é:", idade, "anos.")