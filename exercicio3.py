# Exercício 3 — Preditiva posterior de 10 lançamentos
#
# Contexto:
# - Mesma moeda dos exercícios anteriores. 7 caras em 10 lancamentos
# - Priori Beta(1, 1) + 7 caras em 10 lançamentos -> posteriori Beta(8, 4).
# - Com priori mais forte Beta(10, 10), a posteriori foi Beta(17, 13).
#
# Pergunta:
# Se você lançar a moeda mais 10 vezes, quantas caras espera obter?
# Qual é a chance de sair pelo menos 7 caras?
# E qual é a chance de sair 10 caras em 10 lançamentos?
#
# Antes de rodar, escreva seu chute em comentários:
# - Média esperada de caras com Beta(8, 4):
# - Chance de pelo menos 7 caras: maior ou menor que 50%?
# - Com Beta(17, 13), esses números sobem ou descem? Por quê?
#
# Tarefas:
# 1. Gere 10.000 valores de theta a partir da posteriori Beta(8, 4).
# 2. Para cada theta, simule 10 lançamentos de uma vez e guarde o total
#    de caras daquele cenário. Atenção: aqui o binomial volta a ter n = 10,
#    porque agora cada cenário tem 10 lançamentos, não 1.
# 3. Calcule e imprima:
#    - a média dos totais de caras;
#    - a proporção de cenários com pelo menos 7 caras;
#    - a proporção de cenários com exatamente 10 caras.
# 4. Repita tudo com a posteriori Beta(17, 13) e compare os três números
#    com os do item 3.
# 5. Escreva um comentário final explicando, com suas palavras, por que a
#    chance de pelo menos 7 caras em 10 lançamentos não é a mesma coisa
#    que a probabilidade de cara em um lançamento só (que era ~0,667).
#
# Dicas de raciocínio (sem código pronto):
# - Cada cenário precisa de um theta novo sorteado da posteriori.
#   Não use um theta fixo igual a 0,667 para todos os cenários:
#   a incerteza sobre theta faz parte da previsão.
# - Para contar quantos cenários têm pelo menos 7 caras, você pode
#   percorrer a lista de totais e contar os que satisfazem a condição,
#   do mesmo jeito que contou as caras no exercício 2.
#
# Regras:
# - Escreva o código você mesmo, sem autocomplete de IA.
# - Pode consultar a documentação do NumPy.
# - Use seed = np.random.default_rng(238550), como nos exercícios anteriores.
# - Salve o arquivo e mande o código/saídas para o Bolota revisar.

import numpy as np

seed = np.random.default_rng(238550)

# --- Chute antes de rodar (valores teoricos) ---

media_theta_beta84 = 8 / (8 + 4)
media_esperada_caras_beta84 = 10 * media_theta_beta84
print("Chute media esperada Beta(8,4):", media_esperada_caras_beta84)
# Chance de pelo menos 7 caras: maior que 50%

media_theta_beta1713 = 17 / (17 + 13)
media_esperada_caras_beta1713 = 10 * media_theta_beta1713
print("Chute media esperada Beta(17,13):", media_esperada_caras_beta1713)
# Os numeros descem com Beta(17,13) porque a priori forte puxa a media
# de theta pra perto de 0,5 e concentra mais a distribuicao.

# --- Simulacao com posteriori Beta(8,4) ---

thetas_beta84 = seed.beta(8, 4, 10000)

totais_caras_beta84 = []

for theta in thetas_beta84:
    total_caras_cenario = seed.binomial(10, theta)
    totais_caras_beta84.append(total_caras_cenario)

media_simulada_caras_beta84 = np.mean(totais_caras_beta84)
print("Media simulada Beta(8,4):", media_simulada_caras_beta84)

cenarios_7_ou_mais_beta84 = []

for total_caras in totais_caras_beta84:
    if total_caras >= 7:
        cenarios_7_ou_mais_beta84.append(total_caras)

proporcao_7_ou_mais_beta84 = len(cenarios_7_ou_mais_beta84) / len(totais_caras_beta84)
print("Proporcao 7 ou mais Beta(8,4):", proporcao_7_ou_mais_beta84)

cenarios_10_caras_beta84 = []

for total_caras in totais_caras_beta84:
    if total_caras == 10:
        cenarios_10_caras_beta84.append(total_caras)

proporcao_10_caras_beta84 = len(cenarios_10_caras_beta84) / len(totais_caras_beta84)
print("Proporcao 10 caras Beta(8,4):", proporcao_10_caras_beta84)

# --- Simulacao com posteriori Beta(17,13) ---

thetas_beta1713 = seed.beta(17, 13, 10000)

totais_caras_beta1713 = []

for theta in thetas_beta1713:
    total_caras_cenario = seed.binomial(10, theta)
    totais_caras_beta1713.append(total_caras_cenario)

media_simulada_caras_beta1713 = np.mean(totais_caras_beta1713)
print("Media simulada Beta(17,13):", media_simulada_caras_beta1713)

cenarios_7_ou_mais_beta1713 = []

for total_caras in totais_caras_beta1713:
    if total_caras >= 7:
        cenarios_7_ou_mais_beta1713.append(total_caras)

proporcao_7_ou_mais_beta1713 = len(cenarios_7_ou_mais_beta1713) / len(totais_caras_beta1713)
print("Proporcao 7 ou mais Beta(17,13):", proporcao_7_ou_mais_beta1713)

cenarios_10_caras_beta1713 = []

for total_caras in totais_caras_beta1713:
    if total_caras == 10:
        cenarios_10_caras_beta1713.append(total_caras)

proporcao_10_caras_beta1713 = len(cenarios_10_caras_beta1713) / len(totais_caras_beta1713)
print("Proporcao 10 caras Beta(17,13):", proporcao_10_caras_beta1713)

# Comentario final:
# Cada theta sorteado da posteriori e um valor plausivel para a probabilidade
# de cara em um lancamento, ja que o theta verdadeiro continua desconhecido.
# Em cada cenario uso esse theta para simular 10 lancamentos e guardo o total
# de caras. A proporcao de cenarios com pelo menos 7 caras foi 0,5586, que nao
# e a mesma coisa que os 0,667 de um lancamento so: 0,667 e a media de theta,
# enquanto 0,5586 e a fracao dos totais simulados que passaram de 7, com a
# distribuicao dos totais espalhada entre 0 e 10. A incerteza sobre theta
# tambem engorda as caudas: 10 caras em 10 deu 0,052, bem acima dos cerca de
# 0,017 que daria com theta fixo em 0,667. Com a priori forte Beta(10,10), a
# posteriori Beta(17,13) puxa theta para perto de 0,5, a media de caras cai
# para perto dos 5 de uma moeda honesta e as caudas caem junto: pelo menos 7
# foi para 0,3273 e 10 caras para 0,0085.
