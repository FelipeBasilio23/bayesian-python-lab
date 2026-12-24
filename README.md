# Bayesian Python Lab

Estudos de estatística bayesiana computacional em Python, um exercício de cada vez. A ideia é escrever o código na mão, simular, comparar com o valor teórico e entender o mecanismo antes de formalizar — sem pular direto para a biblioteca pronta.

## Exercícios

| Arquivo | Conceito | Pergunta |
|---|---|---|
| [exercicio1.py](exercicio1.py) | Posteriori Beta-Binomial | 7 caras em 10 lançamentos: como a posteriori muda com priori Beta(1, 1) versus Beta(10, 10)? Média, mediana, variância e intervalo de credibilidade de 90% por simulação. |
| [exercicio2.py](exercicio2.py) | Preditiva posterior | Qual a probabilidade de cara no próximo lançamento, levando em conta a incerteza sobre theta? Simulação Monte Carlo contra o valor teórico: 0,6665 vs. 0,6667 e 0,5672 vs. 0,5667. |

## Como rodar

```bash
pip install numpy
python exercicio1.py
python exercicio2.py
```

Todos os exercícios usam `np.random.default_rng(238550)`, então as saídas são reproduzíveis.

## Próximos passos

- [ ] Preditiva posterior de um lote de 10 lançamentos: por que a incerteza sobre theta engorda as caudas da distribuição
- [ ] Metropolis sem conjugação: amostrar de uma posteriori que não tem forma fechada
- [ ] Regressão bayesiana e diagnóstico de MCMC (R-hat, ESS)

Referências de estudo: *Statistical Rethinking* (McElreath) e *Bayesian Data Analysis* (Gelman et al.).
