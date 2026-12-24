# Exercicio 2 - Preditiva posterior
#
# Contexto:
# No exercicio 1, com priori Beta(1, 1), 7 caras em 10 lancamentos
# geraram a posteriori Beta(8, 4).
#
# Pergunta:
# Qual e a probabilidade de sair cara no proximo lancamento,
# levando em conta a incerteza sobre theta?
#
# Tarefas:
# 1. Gere 10.000 valores de theta da posteriori Beta(8, 4).
# 2. Para cada theta gerado, simule um novo lancamento:
#    cara com probabilidade theta e coroa com probabilidade 1 - theta.
# 3. Calcule a proporcao de caras simuladas. Essa e a estimativa
#    Monte Carlo da probabilidade preditiva posterior.
# 4. Compare com o valor teorico 8 / (8 + 4).
# 5. Repita usando a posteriori Beta(17, 13), vinda da priori Beta(10, 10),
#    e compare com 17 / (17 + 13).
# 6. Escreva um comentario final explicando, com suas palavras,
#    por que nao basta simplesmente responder 0,7.
#
# Regras:
# - Escreva o codigo voce mesmo.
# - Nao use autocomplete de IA.
# - Pode consultar documentacao.
# - Salve o arquivo quando terminar para o Bolota revisar.

import numpy as np

seed = np.random.default_rng(238550)

thetas = seed.beta(8, 4, 10000)

caras = []

for theta in thetas:
    lancamento = seed.binomial(1, theta)
    caras.append(lancamento)

proporcao_caras = np.mean(caras)

print(proporcao_caras)

print(8 / (8 + 4))

thetas1 = seed.beta(17, 13, 10000)

caras1 = []

for theta in thetas1:
    lancamento1 = seed.binomial(1, theta)
    caras1.append(lancamento1)

proporcao_caras1 = np.mean(caras1)

print(proporcao_caras1)

print(17 / (17 + 13))

# Nao basta responder 0,7 porque 0,7 e so a frequencia que eu observei nos
# 10 lancamentos, e theta continua desconhecido. A posteriori Beta(8, 4)
# guarda a incerteza sobre theta e a priori Beta(1, 1) puxa um pouco a
# media pra perto de 0,5, entao a probabilidade do proximo lancamento fica
# 8/12 = 0,667 e nao 0,7. Com a priori Beta(10, 10) a posteriori vira
# Beta(17, 13) e puxa mais ainda pra 0,5, dando 17/30 = 0,567. No fim a
# preditiva de um lancamento so e a media da posteriori, a simulacao so
# estima esse valor: deu 0,6665 contra 0,6667 e 0,5672 contra 0,5667.
