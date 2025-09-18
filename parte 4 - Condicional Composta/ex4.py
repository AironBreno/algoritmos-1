#Pedro comprou um saco de ração, com peso em quilos.
#Ele possui dois gatos, para os quais fornece a quantidade de ração em gramas.
#A quantidade diária de ração fornecida para cada gato é sempre a mesma, para ambos os gatos.
#Faça um programa que receba o peso do saco de ração e 
#a quantidade de ração fornecida para cada gato, 
#calcule e mostre quanto restará de ração no saco após 5 dias de consumo

p_racao=float(input("informe o peso da ração em kg:"))

qt_racao=float(input("informe a quantidade de ração fornecida aos 2 gatos em gramas no total:"))

n_dias_de_consumo=int(input("informe os dias de consumo do gato:"))

qt_rf=qt_racao/2

print("quantidade de ração fonecida para cada gato é de ",qt_rf, "gramas a cada gato.")

c_cat=(qt_racao/1000)*n_dias_de_consumo

resto_saco=p_racao-c_cat

print("a quantidade comsumida dos gatos é de :",c_cat,"kg")

print("o que restou do saco de ração foi :",resto_saco,"kg")


# Este programa calcula a ração restante em um saco após um período de consumo.

# 1. Obtém as informações do usuário
# Pedimos o peso total da ração e a quantidade diária para CADA gato.
peso_saco_kg = float(input("Informe o peso do saco de ração em kg: "))
racao_por_gato_g = float(input("Informe a quantidade diária de ração por gato (em gramas): "))
dias_de_consumo = int(input("Informe o número de dias de consumo: "))

# 2. Faz os cálculos
# Primeiro, o consumo total de todos os gatos ao longo dos dias, já convertido para kg.
consumo_total_kg = ((racao_por_gato_g * 2) * dias_de_consumo) / 1000

# Depois, o que sobrou no saco.
restante_kg = peso_saco_kg - consumo_total_kg

# 3. Exibe o resultado com uma condicional
# Usamos a lógica if/else para decidir se a melhor unidade para mostrar é kg ou g.

# Verificação do consumo total
if consumo_total_kg < 1.0:
    # Se o consumo for menor que 1 kg, converte para gramas
    consumo_total_g = consumo_total_kg * 1000
    print(f"O consumo total dos gatos foi de: {consumo_total_g:.0f} g.")
else:
    # Caso contrário, mostra em kg
    print(f"O consumo total dos gatos foi de: {consumo_total_kg:.2f} kg.")


# Verificação do restante da ração
if restante_kg < 1.0:
    # Se o restante for menor que 1 kg, converte para gramas
    restante_g = restante_kg * 1000
    print(f"O que restou no saco de ração foi: {restante_g:.0f} g.")
else:
    # Caso contrário, mostra em kg
    print(f"O que restou no saco de ração foi: {restante_kg:.2f} kg.")