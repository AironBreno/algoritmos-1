#Construa um algoritmo para determinar se o indivíduo está com um peso favorável.
#Essa situação é determinada através do IMC (Índice de Massa Corpórea),
#que é definida como sendo a relação entre o peso (PESO) e o quadrado da Altura (ALTURA)
#do indivíduo. Ou seja,
#                               IMC=PESO/ ALTURA**2
#
#
# e, a situação do peso é determinada pela tabela abaixo:
# 
##########################################################
#        Condição             |        Situação          #
##########################################################
# IMC abaixo de 20            |      Abaixo do Peso      #
# IMC de 20 até 25            |        Peso normal       #
# IMC de 25 até 30            |        Sobre Peso        #
# IMC de 30 até 40            |          Obeso           #
# IMC de 40 e acima           |      Obeso Mórbido       #
##########################################################

p=float(input("informe seu peso:"))
a=float(input("informe sua altura:"))

IMC= p / a**2

if IMC <20:
    print(" Abaixo do Peso")
elif IMC <25 :
    print("Peso normal")
elif IMC <30 :
    print("Sobre Peso")
elif IMC <40 :
    print("Obeso")
else:
    print("Obeso Morbido")

#p = float(input("informe seu peso:"))
#a = float(input("informe sua altura:"))

#IMC = p / a**2

#print(f"Seu IMC é: {IMC:.2f}") # Bônus: mostrando o IMC formatado!

#if IMC < 20: # "Abaixo de 20"
#    print("Situação: Abaixo do Peso")
#elif IMC < 25: # Se não é < 20, já sabemos que é >= 20. Só precisamos testar se é < 25.
#    print("Situação: Peso normal")
#elif IMC < 30: # Se não é < 25, já sabemos que é >= 25.
#    print("Situação: Sobre Peso")
#elif IMC < 40: # Se não é < 30, já sabemos que é >= 30.
#    print("Situação: Obeso")
#else: # Se não caiu em nenhuma das anteriores, só pode ser >= 40.
#    print("Situação: Obeso Mórbido")