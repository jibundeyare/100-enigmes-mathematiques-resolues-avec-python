# 100 énigmes mathématiques résolues avec python
# 5.03 Suites de Farey

# Algorithmic time complexity: O(n ** 2)
# Algorithmic space complexity: O(n ** 2)

from fractions import Fraction
from pprint import pprint
from timeit import default_timer as timer

# start benchmark
start = timer()

numerators = [13, 24, 11]

n = 99

my_fractions = set()

for denominator in range(1, n + 1):
    for numerator in range(0, denominator):
        my_fractions.add(Fraction(numerator, denominator))

# add 1/1
my_fractions.add(Fraction(1, 1))

# sort fractions
my_fractions = [my_fraction for my_fraction in my_fractions]
my_fractions.sort()

# @debug
# for my_fraction in my_fractions:
#     print(my_fraction)


for i in range(0, len(my_fractions) - 2):
    fraction0 = my_fractions[i]
    fraction1 = my_fractions[i + 1]
    fraction2 = my_fractions[i + 2]

    if fraction0.numerator == 13 and \
       fraction1.numerator == 24 and \
       fraction2.numerator == 11:
        print(fraction0)
        print(fraction1)
        print(fraction2)

# stop benchmark
end = timer()
duration = end - start
print(f'duration={duration}')

# 13/45
# 24/83
# 11/38
# duration=0.08587361499667168

