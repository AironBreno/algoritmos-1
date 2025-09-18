#Construa um algoritmo para determinar a situação (APROVADO/EXAME/REPROVADO) de um aluno,
#dado a sua frequência (FREQ) (porcentagem de 0 a 100%) e sua nota (NOTA) (nota de 0.0 a 10.0),
#sendo que:
#
################################################################################################
#                    Condição                          |         Situação                      #
################################################################################################
# frequencia  até 75 %                                 |          Reprovado                    #
# frequencia  entre 75 % e 100% e Nota até 3.0         |          Reprovado                    #
# frequencia  entre 75 % e 100% e Nota de 3.0 até 7.0  |          Exame                        #
# frequencia  entre 75 % e 100% e Nota de 7.0 até 10.0 |          Aprovado                     #
################################################################################################

n=float(input("informe a nota do aluno:"))

f=float(input("informe a frequencia do aluno:"))

if f < 75:
    print("Reprovado")
else:


 if n < 3 :
    print("reprovado")
 elif n < 7:
    print("exame")
 else:
    print("aprovado")

#if frequencia < 75:
#    print("Reprovado")
#elif frequencia >= 75 and nota < 3.0:
#    print("Reprovado")
#elif frequencia >= 75 and nota < 7.0:
#    print("Exame")
#else: # Aqui a gente assume que a frequencia é >= 75 e a nota é >= 7.0
#    print("Aprovado")
