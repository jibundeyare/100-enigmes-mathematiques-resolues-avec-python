# 4.02

from functools import reduce
from math import floor
from my_lib_combinations import get_combinations

def get_product(numbers: list) -> int:
    return reduce(lambda x, y: x * y, numbers)

n = 1

while True:
    result = int(n)
    divisor = 2
    prime_divisors = [1]
    count = 1

    while result > 1:
        quotient = result / divisor

        if quotient == floor(quotient):
            prime_divisors.append(divisor)
            result = quotient
        else:
            divisor += 1

    all_divisors = set()

    for combination in get_combinations(prime_divisors):
        divisor = get_product(combination)
        all_divisors.add(divisor)

    count = len(all_divisors)

    if count >= 100:
        break

    n += 1

print(n)
print(count)
print(all_divisors)

