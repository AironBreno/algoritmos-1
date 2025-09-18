#A Um comerciante calcula o valor da venda, tendo em vista a tabela a seguir,
#construa um algoritmo que leia o valor da compra e informe ao comerciante
#qual o lucro obtido sobre aquela compra. 
#
##############################################################################
#                    Valor da Compra                   | Valor da Venda      #
#######################################################|######################
# Valor < R$10,00                                      |Lurcro de 70%        #
# R$10,00 <= Valor < R$30,00                           |Lurcro de 50%        #
# R$30,00 <= Valor < R$50,00                           |Lurcro de 40%        #   
# Valor >= R$50,00                                     |Lurcro de 30%        #
##############################################################################

valor=float(input("infomre o valor da compra:"))

lucro=0

if valor < 10:
    lucro= valor *(70/100)
    print(f"o lucro é igual a {lucro} ")
elif valor < 30 :
    lucro= valor *(50/100)
    print(f"o lucro é igual a {lucro} ")
elif valor < 50 :
    lucro= valor *(40/100)
    print(f"o lucro é igual a {lucro} ")
elif valor > 50 :
    lucro= valor *(30/100)
    print(f"o lucro é igual a {lucro} ")



#valor_compra = float(input("Informe o valor da compra: "))

#lucro = 0

#if valor_compra < 10:
#    lucro = valor_compra * 0.70
#elif valor_compra < 30:
#    lucro = valor_compra * 0.50
#elif valor_compra < 50:
#    lucro = valor_compra * 0.40
#else:  
#    lucro = valor_compra * 0.30

#print(f"O lucro obtido sobre a compra de R${valor_compra:.2f} é de R${lucro:.2f}.")