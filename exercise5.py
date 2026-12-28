import numpy as np
# Exercise 5 - Gibbs sampling in a bivariate normal
#
# Goal: implement Gibbs sampling by hand and see, in the numbers, why
# strong correlation makes the chain move slowly.
#
# Consider (x, y) with means 0, standard deviations 1, and correlation rho.
# Compare rho = 0, rho = 0.8, and rho = 0.95.
#
# Reference formulas for the conditionals:
#
#   x | y ~ Normal(rho * y, 1 - rho**2)
#   y | x ~ Normal(rho * x, 1 - rho**2)
#
# The second argument is the variance.
# Do not use multivariate_normal: the idea is to draw one variable at a
# time, conditioning on the other.
#
# Part A - the function
#
# Write a function run_gibbs(rho, n_iterations, rng) that returns
# the draws of x and y. Start at (0, 0).

def run_gibbs(x_initial, y_initial, rho, n_iterations, seed=238550):
    rng = np.random.default_rng(seed)
    x = x_initial
    y = y_initial
    samples = {"x": [], "y": []}
    for n in range(n_iterations):
        x = rng.normal(loc=rho * y, scale=np.sqrt(1 - rho**2))
        y = rng.normal(loc=rho * x, scale=np.sqrt(1 - rho**2))
        samples["x"].append(x)
        samples["y"].append(y)
    return samples

# Part B - run the three cases
#
# For each rho, run 10_000 iterations, discard the first 1_000
# as warmup, and print:
#
#   - mean of x and y
#   - standard deviation of x and y
#   - correlation between x and y
#   - lag-1 autocorrelation of x:
#     correlation between x[:-1] and x[1:]
#
# Before running, write your prediction here:
# what should happen to the recovered correlation and to the
# autocorrelation as rho increases?
#
# Prediction:
# Autocorrelation rises because, as rho increases, Gibbs sampling becomes
# slower, since the conditional distribution becomes narrower.

def summarize_gibbs(samples, rho, discard=1000):
    x = np.array(samples["x"][discard:])
    y = np.array(samples["y"][discard:])

    correlation_xy = np.corrcoef(x, y)[0, 1]
    autocorrelation_x = np.corrcoef(x[:-1], x[1:])[0, 1]

    print(f"rho = {rho}")
    print(f"mean x = {np.mean(x):.4f}, mean y = {np.mean(y):.4f}")
    print(f"std x = {np.std(x):.4f}, std y = {np.std(y):.4f}")
    print(f"correlation x,y = {correlation_xy:.4f}")
    print(f"lag-1 autocorrelation of x = {autocorrelation_x:.4f}")
    print()


gibbs0 = run_gibbs(0, 0, 0, 10000)
gibbs08 = run_gibbs(0, 0, 0.8, 10000)
gibbs09 = run_gibbs(0, 0, 0.95, 10000)

summarize_gibbs(gibbs0, 0)
summarize_gibbs(gibbs08, 0.8)
summarize_gibbs(gibbs09, 0.95)

# Part C - interpretation
#
# Answer in your own words:
#
# 1. Did the recovered correlation match the true rho in all three cases?
# Overall, everything was very close.
# 2. Why does the lag-1 autocorrelation increase as rho increases,
#    if each conditional draw is "correct"?
# Because we are comparing neighboring estimates, they rise since each value
# stays close to the next one. Given y, the new x is drawn based on rho * y
# with the conditional standard deviation; the problem with the conditional
# draw is that it only sees a narrow slice of the joint distribution at a time.
# 3. Connecting with Exercise 4: in Metropolis there was rejection and
#    repetition of the state; in Gibbs there is no rejection.
#    So where is the inefficiency of Gibbs here?
# The inefficiency is in the geometry: with strong correlation, the joint
# distribution becomes a narrow diagonal band. Gibbs moves by alternating
# horizontally and vertically, one axis at a time, so it crosses that band slowly.
# Supporting reading, only if you get stuck: BDA3, section 11.1.
