#Faça um programa que receba o código correspondente ao cargo de um funcionário 
#e seu salário atual e mostre o cargo, o valor do aumento e seu novo salário. 
# Os cargos estão na tabela a seguir:

#################################################################
#  Codigo    |       Cargo         |  Percentual de Aumento     #
#################################################################
#     1      |    Escriturário     |             50%            #
#     2      |     Secretário      |             35%            # 
#     3      |       Caixa         |             20%            #
#     4      |      Gerente        |             10%            # 
#     5      |      Diretor        |      Não tem aumento       #
#################################################################

cod=int(input("informe o seu codigo:"))

cargo=(input("informe o seu cargo:"))

sal_atual=float(input("informe o seu salario:"))

if cod == 1 and cargo == "Escriturario":
    cod=sal_atual*0.5
    nv_sal=sal_atual + cod 
    print(f"o aumento do seu salario é : {cod:.2f} ")
    print(f"o seu novo salrio sera de :{nv_sal:.2f}")
elif cod == 2 and cargo == "Secretario":
    cod=sal_atual*0.35
    nv_sal=sal_atual + cod  
    print(f"o aumento do seu salario é {cod:.2f}")
    print(f"o seu novo salario sera de :{nv_sal:.2f}")
elif cod == 3 and cargo == "Caixa":
    cod=sal_atual*0.2 
    nv_sal=sal_atual + cod 
    print(f"o aumento do seu salario é {cod:.2f}")
    print(f"o seu novo salario sera de :{nv_sal:.2f}")
elif cod == 4 and cargo == "Gerente":
    cod=sal_atual*0.1 
    nv_sal=sal_atual + cod 
    print(f"o aumento do seu salario é {cod:.2f}")
    print(f"o seu novo salario sera de :{nv_sal:.2f}")
elif cod == 5 and cargo == "Diretor":
    cod=sal_atual
    nv_sal=sal_atual
    print(f"o aumento do seu salario é : {cod:.2f}")
    print(f"o seu novo salario sera de :{nv_sal:.2f}")
else:
    print("codigo errado")

# Este programa calcula o aumento salarial com base no código do cargo.

# 1. Receber as informações do funcionário
# Pedimos apenas o código do cargo, pois ele já determina o cargo e o percentual de aumento.
codigo_cargo = int(input("Informe o seu código de cargo (1 a 5): "))
salario_atual = float(input("Informe o seu salário atual: "))

# Variáveis para armazenar os resultados
nome_cargo = ""
percentual_aumento = 0.0

# 2. Usa a condicional composta para determinar o aumento e o cargo
# Checamos apenas o código para tomar a decisão.
if codigo_cargo == 1:
    nome_cargo = "Escriturário" 
    percentual_aumento = 0.50 
elif codigo_cargo == 2:
    nome_cargo = "Secretário" 
    percentual_aumento = 0.35 
    nome_cargo = "Caixa" 
    percentual_aumento = 0.20 
elif codigo_cargo == 4:
    nome_cargo = "Gerente" 
    percentual_aumento = 0.10 
elif codigo_cargo == 5:
    nome_cargo = "Diretor" 
    percentual_aumento = 0.0 # Diretores não tem aumento 
else:
    # Se o código não for válido, exibe uma mensagem de erro e não faz o cálculo.
    print("Código de cargo inválido.")
    percentual_aumento = -1 # Usa um valor negativo para indicar erro

# 3. Calcula e mostra os resultados, somente se o código for válido
if percentual_aumento != -1:
    valor_aumento = salario_atual * percentual_aumento
    novo_salario = salario_atual + valor_aumento
    
    # Exibe o resultado final com as informações completas.
    print("-" * 30)
    print(f"Cargo: {nome_cargo}")
    print(f"Salário Atual: R$ {salario_atual:.2f}")
    print(f"Valor do Aumento: R$ {valor_aumento:.2f}")
    print(f"Novo Salário: R$ {novo_salario:.2f}")
    print("-" * 30)