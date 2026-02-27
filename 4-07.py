# 100 énigmes mathématiques résolues avec python
# 4.07

# Analysis
#
# Instead of searching a number that is divisible by all numbers up to 20,
# we can build that number.
#
# We first need to find the prime factorsof all numbers up to 20.
# Then, for all prime factors, we need to keep the ones with the greatest exponents. 
# The product of all the primes with their exponent will be a number that is by definition divisible by all the integers up to 20.

# Algorithmic time complexity: O(n ** 2)
# Algorithmic space complexity: O(n * log(n))

from pprint import pprint
from timeit import default_timer as timer
from my_lib_primes import get_primes
from my_lib_primes import get_prime_factors

# start benchmark
start = timer()

limit = 20

primes = get_primes(limit)
all_prime_factors = {}

for i in range(2, limit + 1):
    prime_factors = get_prime_factors(i, primes)
    all_prime_factors[i] = prime_factors

# @debug
# print(all_prime_factors)

max_prime_factors = {}

for i, prime_factors in all_prime_factors.items():
    # @debug
    # print(i, prime_factors)

    for prime, exponent in prime_factors.items():
        # @debug
        # print(prime, exponent)

        if prime not in max_prime_factors:
            max_prime_factors[prime] = exponent
        else:
            if exponent > max_prime_factors[prime]:
                max_prime_factors[prime] = exponent
                
# @debug
# print(max_prime_factors)

# build integer that is divisible by all integers from 1 to 20
result = 1

for prime, exponent in max_prime_factors.items():
    result *= prime ** exponent

# check divisibility
for i in range(2, limit + 1):
    if result % i != 0:
        print(f'error: {result} % {i} = {n % i}')

print(f'result={result}')

# stop benchmark
end = timer()
duration = end - start
print(f'duration={duration}')

# result=232792560
# duration=0.0001431959681212902

