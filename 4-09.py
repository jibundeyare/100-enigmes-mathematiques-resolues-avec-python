# 100 énigmes mathématiques résolues avec python
# 4.09

# Algorithmic time complexity: O(n ** 2)
# Algorithmic space complexity: O(1)

from pprint import pprint
from timeit import default_timer as timer

# start benchmark
start = timer()

n = 1
count = 0

while True:
    aliquot_parts = [1]
    aliquot_sum = 0

    # get aliquot parts, i.e. proper divisors
    for i in range(2, n // 2 + 1):
        if n % i == 0:
            aliquot_parts.append(i)

    # get aliquot sum, i.e. sum of all the proper divisors
    for aliquot_part in aliquot_parts:
        aliquot_sum += aliquot_part

    if aliquot_sum == n:
        # we have a perfect number
        # i.e. a number equal to the sum of the aliquot parts
        print(f'n={n}')
        print(f'aliquot_parts={aliquot_parts}')

        count += 1

        if count == 5:
            break

    n += 1

# stop benchmark
end = timer()
duration = end - start
print(f'duration={duration}')

# n=1
# aliquot_parts=[1]
# n=6
# aliquot_parts=[1, 2, 3]
# n=28
# aliquot_parts=[1, 2, 4, 7, 14]
# n=496
# aliquot_parts=[1, 2, 4, 8, 16, 31, 62, 124, 248]
# n=8128
# aliquot_parts=[1, 2, 4, 8, 16, 32, 64, 127, 254, 508, 1016, 2032, 4064]
# duration=2.947849084972404

