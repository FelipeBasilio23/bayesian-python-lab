# Exercise 1 - Beta-Binomial posterior
#
# Context:
# You flipped a coin 10 times and observed 7 heads.
# Theta is the unknown probability of heads.
#
# Tasks:
# 1. Use a Beta(1, 1) prior and calculate the posterior parameters.
# 2. Generate 10,000 samples from the posterior.
# 3. Calculate and print the mean, the median, and a 90% credible interval.
# 4. Repeat using a Beta(10, 10) prior.
# 5. Compare the results and write, in a comment at the end of the file,
#    what changed and why the second prior pulls the posterior toward 0.5.
#
# Rules:
# - Write the code yourself.
# - Do not use AI autocomplete.
# - You may consult documentation.
# - Save the file when you finish so Bolota can review it.
#
# Supporting formulas:
#
# Beta(a, b) density, for theta between 0 and 1:
# f(theta) = theta^(a - 1) * (1 - theta)^(b - 1) / B(a, b)
#
# B(a, b) is the Beta function, the constant that normalizes the density.
# For this exercise, you do not need to implement B(a, b) from scratch.
#
# Binomial likelihood, with y heads in n flips:
# L(theta) proportional to theta^y * (1 - theta)^(n - y)
#
# If the prior is Beta(a, b), the posterior is:
# Beta(a + y, b + n - y)
#
# To generate samples, you may use NumPy.
# The goal is to understand the Bayesian update, not reinvent the Beta generator.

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

#When beta gets larger, you are putting more weight on the successes, so the distribution gets tighter around the mean.
#The Beta(10, 10) prior works as if I had seen 10 heads and 10 tails, which pulls the mean closer to 0.5, which would be the behavior of a fair coin, 0.5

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
