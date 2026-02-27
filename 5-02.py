# 100 énigmes mathématiques résolues avec python
# 5.02

# Analysis
#
# 3 / 7 = 1 / 3 + 1 / 11 + 1 / 231
#
# a = 1 / 3 + 1 / 11 + 1 / 231
# <=> a = (11 / 11) * (1 / 3) + (3 / 3) * (1 / 11) + 1 / 231
# <=> a = 11 / 33 + 3 / 33 + 1 / 231
# <=> a = 14 / 33 + 1 / 231
# <=> a = (231 / 231) * (14 / 33) + (33 / 33) * (1 / 231)
# <=> a = 3234 / 7623 + 33 / 7623
# <=> a = 3267 / 7623
# <=> a = (3267 / 1089) / (7623 / 1089)
# <=> a = 3 / 7
#
# Computing the sum did not give any clue.
# But wondering why the egyptian fractions start with 1 / 3 instead of
# 1 / 2 gave me an important clue.
# The egyption fraction 1 / 2 is greater than 3 / 7 but 1 / 3 is lower
# than 3 / 7.
# The procedure then appeared clearly: one just needs to keep
# subtracting smaller and smaller egyptian fraction until the difference
# is null:
#
# 3 / 7 - 1 / 2 < 0, so we can't use 1 / 2
# 3 / 7 - 1 / 3 = 9 / 21 - 7 / 21 = 2 / 21, so the first egyptian
# fraction is 1 / 3.
# 2 / 21 - 1 / 4 < 0, so we can't use 1 / 4
# 2 / 21 - 1 / 5 < 0, so we can't use 1 / 5
# ...
# 2 / 21 - 1 / 10 < 0, so we can't use 1 / 10
# 2 / 21 - 1 / 11 = 22 / 231 - 21 / 231 = 1 / 231, so the second
# egyption fraction is 1 / 11.
# And finaly, 1 / 231 which is the remainder, is the last egyptian
# fraction.

# Algorithmic time complexity: O(n)
# Algorithmic space complexity: O(1)

from pprint import pprint
from timeit import default_timer as timer

# start benchmark
start = timer()

n_numerator = 17
n_denominator = 19
egyptian_denominator = 2
egyptian_denominators = []

while n_numerator > 0:
    delta = n_numerator * egyptian_denominator - n_denominator

    if delta < 0:
        egyptian_denominator += 1
    else:
        print(f'egyptian_denominator={egyptian_denominator}')
        egyptian_denominators.append(egyptian_denominator)
        n_numerator = delta
        n_denominator *= egyptian_denominator
        egyptian_denominator += 1

print(f'egyptian_denominators={egyptian_denominators}')

# stop benchmark
end = timer()
duration = end - start
print(f'duration={duration}')

# egyptian_denominator=2
# egyptian_denominator=3
# egyptian_denominator=17
# egyptian_denominator=388
# egyptian_denominator=375972
# egyptian_denominators=[2, 3, 17, 388, 375972]
# duration=0.17368305299896747

