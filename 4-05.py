# 100 énigmes mathématiques résolues avec python
# 4.05

# Algorithmic time complexity: O(n ** 2)
# Algorithmic space complexity: O(n)

from my_lib_primes import get_primes
from pprint import pprint
from timeit import default_timer as timer

# start benchmark
start = timer()

def get_rotations(n: int) -> list[int]:
    rotations = [n]
    n_str = str(n)
    for i in range(1, len(n_str)):
        rotation = int(n_str[i:] + n_str[0:i])
        rotations.append(rotation)

    return rotations

limit = 99999
primes = get_primes(limit)

# keep 5-digits primes only
primes = list(filter(lambda x: x >= 10000, primes))

# remove excluded prime numbers from list
exclusions = get_rotations(11939)

for exclusion in exclusions:
    primes.remove(exclusion)

# find rotations that are all prime numbers
while len(primes):
    # get index of last item
    i = len(primes) - 1
    prime = primes[i]

    # get rotations of this prime number
    rotations = get_rotations(prime)

    # check if all rotations are prime numbers
    found = True

    for rotation in rotations:
        if rotation not in primes:
            found = False

    if found:
        print(rotations)
        break

    del primes[i]

# stop benchmark
end = timer()
duration = end - start
print(f'{duration=}')

