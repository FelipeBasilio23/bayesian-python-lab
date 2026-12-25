# Bayesian Python Lab

Estudos de estatística bayesiana computacional em Python, um exercício de cada vez. A ideia é escrever o código na mão, simular, comparar com o valor teórico e entender o mecanismo antes de formalizar — sem pular direto para a biblioteca pronta.

## Exercícios

| Arquivo | Conceito | Pergunta |
|---|---|---|
| [exercicio1.py](exercicio1.py) | Posteriori Beta-Binomial | 7 caras em 10 lançamentos: como a posteriori muda com priori Beta(1, 1) versus Beta(10, 10)? Média, mediana, variância e intervalo de credibilidade de 90% por simulação. |
| [exercicio2.py](exercicio2.py) | Preditiva posterior | Qual a probabilidade de cara no próximo lançamento, levando em conta a incerteza sobre theta? Simulação Monte Carlo contra o valor teórico: 0,6665 vs. 0,6667 e 0,5672 vs. 0,5667. |
| [exercicio3.py](exercicio3.py) | Preditiva posterior de um lote | Em mais 10 lançamentos, quantas caras esperar, qual a chance de pelo menos 7 e de 10 em 10? Com Beta(8, 4): média 6,66, pelo menos 7 em 55,9% dos cenários e 10 caras em 5,2% — a incerteza sobre theta engorda as caudas. Com Beta(17, 13), tudo cai em direção à moeda honesta. |
| [exercicio4.py](exercicio4.py) | Metropolis sem conjugação | Como amostrar da posteriori Beta(8, 4) fingindo que `rng.beta(...)` não existe? Random-walk Metropolis com passo 0,10 recuperou média 0,666, desvio-padrão 0,133 e IC 90% [0,434; 0,865], perto dos valores teóricos. Passo pequeno aceita quase tudo e explora devagar; passo grande explora longe e rejeita muito. |

## Como rodar

```bash
pip install numpy
python exercicio1.py
python exercicio2.py
python exercicio3.py
python exercicio4.py
```

Todos os exercícios usam `np.random.default_rng(238550)`, então as saídas são reproduzíveis.

## Próximos passos

- [x] Preditiva posterior de um lote de 10 lançamentos: por que a incerteza sobre theta engorda as caudas da distribuição
- [x] Metropolis sem conjugação: amostrar de uma posteriori que não tem forma fechada
- [ ] Gibbs sampling com parâmetros correlacionados
- [ ] Regressão bayesiana e diagnóstico de MCMC (R-hat, ESS)

Referências de estudo: *Statistical Rethinking* (McElreath) e *Bayesian Data Analysis* (Gelman et al.).
