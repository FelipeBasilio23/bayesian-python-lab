# Exercise 2 - Posterior predictive
#
# Context:
# In exercise 1, with a Beta(1, 1) prior, 7 heads in 10 flips
# generated the Beta(8, 4) posterior.
#
# Question:
# What is the probability of heads on the next flip,
# taking into account the uncertainty about theta?
#
# Tasks:
# 1. Generate 10,000 theta values from the Beta(8, 4) posterior.
# 2. For each generated theta, simulate a new flip:
#    heads with probability theta and tails with probability 1 - theta.
# 3. Calculate the proportion of simulated heads. That is the Monte Carlo
#    estimate of the posterior predictive probability.
# 4. Compare with the theoretical value 8 / (8 + 4).
# 5. Repeat using the Beta(17, 13) posterior, which came from the Beta(10, 10) prior,
#    and compare with 17 / (17 + 13).
# 6. Write a final comment explaining, in your own words,
#    why simply answering 0.7 is not enough.
#
# Rules:
# - Write the code yourself.
# - Do not use AI autocomplete.
# - You may consult documentation.
# - Save the file when you finish so Bolota can review it.

import numpy as np

seed = np.random.default_rng(238550)

thetas = seed.beta(8, 4, 10000)

heads = []

for theta in thetas:
    flip = seed.binomial(1, theta)
    heads.append(flip)

proportion_heads = np.mean(heads)

print(proportion_heads)

print(8 / (8 + 4))

thetas1 = seed.beta(17, 13, 10000)

heads1 = []

for theta in thetas1:
    flip1 = seed.binomial(1, theta)
    heads1.append(flip1)

proportion_heads1 = np.mean(heads1)

print(proportion_heads1)

print(17 / (17 + 13))

# Simply answering 0.7 is not enough because 0.7 is only the frequency I observed in
# the 10 flips, and theta is still unknown. The Beta(8, 4) posterior
# keeps the uncertainty about theta, and the Beta(1, 1) prior pulls the
# mean a little toward 0.5, so the probability of the next flip is
# 8/12 = 0.667 and not 0.7. With the Beta(10, 10) prior, the posterior becomes
# Beta(17, 13) and pulls even more toward 0.5, giving 17/30 = 0.567. In the end, the
# predictive probability for a single flip is the posterior mean; the simulation only
# estimates that value: it gave 0.6665 versus 0.6667 and 0.5672 versus 0.5667.
