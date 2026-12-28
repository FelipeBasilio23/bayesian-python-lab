# Bayesian Python Lab

Computational Bayesian statistics studies in Python, one exercise at a time. The idea is to write the code by hand, simulate, compare with the theoretical value, and understand the mechanism before formalizing it — without jumping straight to a ready-made library.

## Exercises

| File | Concept | Question |
|---|---|---|
| [exercise1.py](exercise1.py) | Beta-Binomial posterior | 7 heads in 10 flips: how does the posterior change with a Beta(1, 1) prior versus a Beta(10, 10) prior? Mean, median, variance, and 90% credible interval by simulation. |
| [exercise2.py](exercise2.py) | Posterior predictive | What is the probability of heads on the next flip, taking into account the uncertainty about theta? Monte Carlo simulation against the theoretical value: 0.6665 vs. 0.6667 and 0.5672 vs. 0.5667. |
| [exercise3.py](exercise3.py) | Posterior predictive for a batch | In 10 more flips, how many heads should we expect, what is the chance of at least 7, and what is the chance of 10 out of 10? With Beta(8, 4): mean 6.66, at least 7 in 55.9% of scenarios, and 10 heads in 5.2% — uncertainty about theta fattens the tails. With Beta(17, 13), everything falls toward the fair coin. |
| [exercise4.py](exercise4.py) | Metropolis without conjugacy | How can we sample from the Beta(8, 4) posterior while pretending `rng.beta(...)` does not exist? Random-walk Metropolis with step size 0.10 recovered mean 0.666, standard deviation 0.133, and 90% CI [0.434, 0.865], close to the theoretical values. A small step size accepts almost everything and explores slowly; a large step size explores far and rejects a lot. |
| [exercise5.py](exercise5.py) | Gibbs sampling with correlated parameters | In a bivariate normal, what happens as rho rises from 0 to 0.8 and 0.95? The recovered correlations were 0.006, 0.806, and 0.954, while lag-1 autocorrelation of x rose from -0.002 to 0.659 and 0.914: each conditional draw is correct, but strong correlation makes the chain cross a narrow diagonal band slowly. |

## How to run

```bash
pip install numpy
python exercise1.py
python exercise2.py
python exercise3.py
python exercise4.py
python exercise5.py
```

All exercises use `np.random.default_rng(238550)`, so the outputs are reproducible.

## Next steps

- [x] Posterior predictive for a batch of 10 flips: why uncertainty about theta fattens the tails of the distribution
- [x] Metropolis without conjugacy: sampling from a posterior with no closed form
- [x] Gibbs sampling with correlated parameters
- [ ] Bayesian regression and MCMC diagnostics (R-hat, ESS)

Study references: Statistical Rethinking (McElreath) and Bayesian Data Analysis (Gelman et al.).
