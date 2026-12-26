# Exercise 3 — Posterior predictive for 10 flips
#
# Context:
# - Same coin as the previous exercises. 7 heads in 10 flips
# - Beta(1, 1) prior + 7 heads in 10 flips -> Beta(8, 4) posterior.
# - With a stronger Beta(10, 10) prior, the posterior was Beta(17, 13).
#
# Question:
# If you flip the coin 10 more times, how many heads do you expect to get?
# What is the chance of getting at least 7 heads?
# And what is the chance of getting 10 heads in 10 flips?
#
# Before running it, write your guess in comments:
# - Expected mean number of heads with Beta(8, 4):
# - Chance of at least 7 heads: greater or less than 50%?
# - With Beta(17, 13), do those numbers go up or down? Why?
#
# Tasks:
# 1. Generate 10,000 theta values from the Beta(8, 4) posterior.
# 2. For each theta, simulate 10 flips at once and store the total
#    number of heads in that scenario. Careful: here the binomial goes back to n = 10,
#    because now each scenario has 10 flips, not 1.
# 3. Calculate and print:
#    - the mean of the head totals;
#    - the proportion of scenarios with at least 7 heads;
#    - the proportion of scenarios with exactly 10 heads.
# 4. Repeat everything with the Beta(17, 13) posterior and compare the three numbers
#    with the ones from item 3.
# 5. Write a final comment explaining, in your own words, why the
#    chance of at least 7 heads in 10 flips is not the same thing
#    as the probability of heads on a single flip (which was ~0.667).
#
# Reasoning tips (no ready-made code):
# - Each scenario needs a new theta drawn from the posterior.
#   Do not use a fixed theta equal to 0.667 for every scenario:
#   uncertainty about theta is part of the prediction.
# - To count how many scenarios have at least 7 heads, you can
#   go through the list of totals and count the ones that satisfy the condition,
#   the same way you counted heads in exercise 2.
#
# Rules:
# - Write the code yourself, with no AI autocomplete.
# - You may consult the NumPy documentation.
# - Use seed = np.random.default_rng(238550), as in the previous exercises.
# - Save the file and send the code/outputs for Bolota to review.

import numpy as np

seed = np.random.default_rng(238550)

# --- Guess before running (theoretical values) ---

mean_theta_beta84 = 8 / (8 + 4)
expected_mean_heads_beta84 = 10 * mean_theta_beta84
print("Expected mean guess Beta(8,4):", expected_mean_heads_beta84)
# Chance of at least 7 heads: greater than 50%

mean_theta_beta1713 = 17 / (17 + 13)
expected_mean_heads_beta1713 = 10 * mean_theta_beta1713
print("Expected mean guess Beta(17,13):", expected_mean_heads_beta1713)
# The numbers go down with Beta(17,13) because the strong prior pulls the mean
# of theta toward 0.5 and concentrates the distribution more.

# --- Simulation with Beta(8,4) posterior ---

thetas_beta84 = seed.beta(8, 4, 10000)

head_totals_beta84 = []

for theta in thetas_beta84:
    scenario_head_total = seed.binomial(10, theta)
    head_totals_beta84.append(scenario_head_total)

simulated_mean_heads_beta84 = np.mean(head_totals_beta84)
print("Simulated mean Beta(8,4):", simulated_mean_heads_beta84)

scenarios_7_or_more_beta84 = []

for head_total in head_totals_beta84:
    if head_total >= 7:
        scenarios_7_or_more_beta84.append(head_total)

proportion_7_or_more_beta84 = len(scenarios_7_or_more_beta84) / len(head_totals_beta84)
print("Proportion 7 or more Beta(8,4):", proportion_7_or_more_beta84)

scenarios_10_heads_beta84 = []

for head_total in head_totals_beta84:
    if head_total == 10:
        scenarios_10_heads_beta84.append(head_total)

proportion_10_heads_beta84 = len(scenarios_10_heads_beta84) / len(head_totals_beta84)
print("Proportion 10 heads Beta(8,4):", proportion_10_heads_beta84)

# --- Simulation with Beta(17,13) posterior ---

thetas_beta1713 = seed.beta(17, 13, 10000)

head_totals_beta1713 = []

for theta in thetas_beta1713:
    scenario_head_total = seed.binomial(10, theta)
    head_totals_beta1713.append(scenario_head_total)

simulated_mean_heads_beta1713 = np.mean(head_totals_beta1713)
print("Simulated mean Beta(17,13):", simulated_mean_heads_beta1713)

scenarios_7_or_more_beta1713 = []

for head_total in head_totals_beta1713:
    if head_total >= 7:
        scenarios_7_or_more_beta1713.append(head_total)

proportion_7_or_more_beta1713 = len(scenarios_7_or_more_beta1713) / len(head_totals_beta1713)
print("Proportion 7 or more Beta(17,13):", proportion_7_or_more_beta1713)

scenarios_10_heads_beta1713 = []

for head_total in head_totals_beta1713:
    if head_total == 10:
        scenarios_10_heads_beta1713.append(head_total)

proportion_10_heads_beta1713 = len(scenarios_10_heads_beta1713) / len(head_totals_beta1713)
print("Proportion 10 heads Beta(17,13):", proportion_10_heads_beta1713)

# Final comment:
# Each theta drawn from the posterior is a plausible value for the probability
# of heads on one flip, since the true theta is still unknown.
# In each scenario I use that theta to simulate 10 flips and store the total
# number of heads. The proportion of scenarios with at least 7 heads was 0.5586, which is not
# the same thing as the 0.667 for a single flip: 0.667 is the mean of theta,
# while 0.5586 is the fraction of simulated totals that exceeded 7, with the
# distribution of totals spread between 0 and 10. Uncertainty about theta
# also fattens the tails: 10 heads in 10 came out at 0.052, well above the roughly
# 0.017 it would give with theta fixed at 0.667. With the strong Beta(10,10) prior, the
# Beta(17,13) posterior pulls theta toward 0.5, the mean number of heads falls
# toward the 5 of a fair coin, and the tails fall with it: at least 7
# went to 0.3273 and 10 heads to 0.0085.
