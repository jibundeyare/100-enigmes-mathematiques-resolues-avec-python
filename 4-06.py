# 100 énigmes mathématiques résolues avec python
# 4.06

# Algorithmic time complexity: O(n ** 3)
# Algorithmic space complexity: O(n)

from my_lib_primes import get_primes
from pprint import pprint
from timeit import default_timer as timer

# start benchmark
start = timer()

integers = set()
powers = [1]
power = 1
counter_examples = []

while True:
    primes = get_primes(power)

    for power in powers:
        for prime in primes:
            integer = power + prime

            if integer % 2 == 1:
                integers.add(integer)

    # @debug
    # print(powers)
    # print(primes)
    # print(integers)
    # print()

    for i in range(3, primes[-1] + 1, 2):
        if i not in integers and i not in counter_examples:
            counter_examples.append(i)

    if power == 512:
        print(f'stop search at power={power}')
        break

    power += power
    powers.append(power)

for counter_example in counter_examples:
    print(f'counter_example={counter_example}')

# stop benchmark
end = timer()
duration = end - start
print(f'duration={duration}')

# stop search at power=512
# counter_example=127
# counter_example=149
# counter_example=251
# counter_example=331
# counter_example=337
# counter_example=373
# counter_example=509
# duration=0.0020815689931623638

