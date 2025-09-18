#Escreva um algoritmo que leia o código de um determinado produto e mostre a sua classificação.
#Utilize a seguinte tabela como referência:

###########################################################
#       Condição       |            Situação              #
###########################################################
# 1                    | Alimento não-perecível           #
# 2,3 ou 4             | Alimento perecível               #
# 5 ou 6               | Vestuário                        #
# 7                    | Higiene pessoal                  #
# 8 até 15             | Limpeza e utensílios domésticos  #
#Qualquer outro código | Inválido                         #
###########################################################

cod=int(input("informe o seu codigo:"))

n_situa=""

if cod ==1:
    n_situa="Alimento não-perecivel"
elif cod <=4:  
    n_situa="Alimento perecivel"
elif cod == 5 or cod == 6:  
    n_situa=" Vestuário"
elif cod == 7:  
    n_situa="Higiene pessoal"
elif cod <=15:  
    n_situa="Limpeza e utenciolios domesticos"
else:
    print("invalido")

print("-"*30)
print(f"Codinção:{cod:}")
print(f"Situação:{n_situa:}")
print("-"*30)