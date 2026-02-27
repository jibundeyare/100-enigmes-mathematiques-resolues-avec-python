# 100 énigmes mathématiques résolues avec python
# 5.01

# Analysis
#
# (a / b) ** 3 + (c / d) ** 3 = 6
# <=> a ** 3 / b ** 3 + c ** 3 / d ** 3 = 6
# <=> a ** 3 * d ** 3 / b ** 3 * d ** 3 + b ** 3 * c ** 3 / b ** 3 * d ** 3 = 6
# <=> (a ** 3 * d ** 3 + b ** 3 * c ** 3) / b ** 3 * d ** 3 = 6
# <=> a ** 3 * d ** 3 + b ** 3 * c ** 3 = 6 * b ** 3 * d ** 3
# <=> (a * d) ** 3 + (b * c) ** 3 = 6 * (b * d) ** 3
#
# This product form of the equation ensures we'll find an exact solution, not an artefact due to the way floating point numbers are stored in the computer's memory.
#
# Let x a positive integer:
# x < 1
# <=> x * x < x * 1
# <=> x ** 2 < x
# <=> x ** 2 < 1
# <=> x ** 2 * x < 1 * x
# <=> x ** 3 < x
# <=> x ** 3 < 1
#
# This means that at least one of the terms must be greater than 1 so the sum adds up to 6.
# This leads to the fact that at least one of the numerator must be greater than it's denominator.
#
# a > b > 1
# a >= c > 0
# a >= d > 1
#
# Algorithmic time complexity: O(n ** 4)
# Algorithmic space complexity: O(1)

from pprint import pprint
from timeit import default_timer as timer

# start benchmark
start = timer()

limit = 1
print(f'limit={limit}')
print()

count = 0
a = 0

while True:
    found = False

    for b in range(a - 1, 1, -1):
        for c in range(a, 0, -1):
            for d in range(a, 1, -1):
                if (a * d) ** 3 + (b * c) ** 3 == 6 * (b * d) ** 3:
                    print(f'a={a}')
                    print(f'b={b}')
                    print(f'c={c}')
                    print(f'd={d}')
                    print()

                    count += 1

                if count == limit:
                    found = True
                    break

            if found:
                break

        if found:
            break

    if found:
        break

    a += 1

# stop benchmark
end = timer()
duration = end - start
print(f'duration={duration}')

# limit=1
#
# a=37
# b=21
# c=17
# d=21
#
# duration=0.35630608099745587

# limit=3
#
# a=37
# b=21
# c=17
# d=21
#
# a=74
# b=42
# c=51
# d=63
#
# a=74
# b=42
# c=34
# d=42
#
# duration=6.659968167950865

