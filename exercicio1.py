# Exercicio 1 - Posteriori Beta-Binomial
#
# Contexto:
# Voce lancou uma moeda 10 vezes e observou 7 caras.
# Theta e a probabilidade desconhecida de sair cara.
#
# Tarefas:
# 1. Use uma priori Beta(1, 1) e calcule os parametros da posteriori.
# 2. Gere 10.000 amostras da posteriori.
# 3. Calcule e imprima a media, a mediana e um intervalo de credibilidade de 90%.
# 4. Repita usando uma priori Beta(10, 10).
# 5. Compare os resultados e escreva, em um comentario no final do arquivo,
#    o que mudou e por que a segunda priori puxa a posteriori para perto de 0,5.
#
# Regras:
# - Escreva o codigo voce mesmo.
# - Nao use autocomplete de IA.
# - Pode consultar documentacao.
# - Salve o arquivo quando terminar para o Bolota revisar.
#
# Formulas de apoio:
#
# Densidade Beta(a, b), para theta entre 0 e 1:
# f(theta) = theta^(a - 1) * (1 - theta)^(b - 1) / B(a, b)
#
# B(a, b) e a funcao Beta, a constante que normaliza a densidade.
# Para este exercicio, voce nao precisa implementar B(a, b) do zero.
#
# Verossimilhanca binomial, com y caras em n lancamentos:
# L(theta) proporcional a theta^y * (1 - theta)^(n - y)
#
# Se a priori e Beta(a, b), a posteriori e:
# Beta(a + y, b + n - y)
#
# Para gerar amostras, pode usar NumPy.
# O objetivo e entender a atualizacao bayesiana, nao reinventar o gerador Beta.

import numpy as np

seed = np.random.default_rng(238550)

beta = seed.beta(1,1)

random_n = seed.beta(8,4, 10000)

mean_simulation = np.mean(random_n)

print(mean_simulation)

median_simulation = np.median(random_n)

print(median_simulation)

var_simulation = np.var(random_n)

print(var_simulation)

cred_interval = np.percentile(random_n, [5, 95])

print(cred_interval)

beta1 = seed.beta(10,10)

random_n1 = seed.beta(17,13, 10000)

mean_simulation1 = np.mean(random_n1)

print(mean_simulation1)

median_simulation1 = np.median(random_n1)

print(median_simulation1)

var_simulation1 = np.var(random_n1)

print(var_simulation1)

cred_interval1 = np.percentile(random_n1, [5, 95])

print(cred_interval1)

#Quando o beta fica maior, você está colocando mais peso nos sucessos, então a distribuição fica mais apertada em volta da média.
#A priori Beta 10, 10 funciona como se eu tivesse visto 10 casos de caras e coroas oque puxa a média mais próximo de 0,5 oque seria o comportamento de uma moeda honesta que é 0,5 

beta2 = seed.beta(100,100)

random_n2 = seed.beta(107,103, 10000)

mean_simulation2 = np.mean(random_n2)

print(mean_simulation2)

median_simulation2 = np.median(random_n2)

print(median_simulation2)

var_simulation2 = np.var(random_n2)

print(var_simulation2)

cred_interval2 = np.percentile(random_n2, [5, 95])

print(cred_interval2)