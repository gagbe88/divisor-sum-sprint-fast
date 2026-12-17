# Divisor Sum Sprint in Python

This repository holds my entry for the make.fun contest Divisor Sum Sprint, slug u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3. The program reads the numbers, divides out every prime below ten thousand, proves the rest prime or composite with a deterministic Miller Rabin test over the seven bases that settle every 64 bit integer, and splits composites with a Pollard rho search that uses Brent cycle detection in batches of 256, with a perfect square check before each split. Each answer is built from the prime exponents as a product of geometric sums, so sums larger than 64 bits stay exact, and repeated numbers are answered from a cache.

[![make.fun contest](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![contest rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/gagbe88/divisor-sum-sprint-fast/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![contest reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/gagbe88/divisor-sum-sprint-fast/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
