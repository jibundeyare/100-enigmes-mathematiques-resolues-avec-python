# 3.04

from math import floor
from math import log

# last value before exponentiation becomes greater than 9999:
# 1 ** 9
# 2 ** 9
# 3 ** 8
# 4 ** 6
# 5 ** 5
# 6 ** 5
# 7 ** 4
# 8 ** 4
# 9 ** 4
#
# This value can be obtained using
# n_max = floor(log(9999) / log(a))
# where 'a' is the base of the exponentiation.

# Algorithmic time complexity: O(n ** 4)
# Algorithmic space complexity: O(?)

for a in range(1, 10):
    if a == 1:
        n_max = 10
    else:
        n_max = floor(log(9999) / log(a))
        n_max = min(9, n_max)
        n_max += 1

    for b in range(1, 10):
        if b == 1:
            m_max = 10
        else:
            m_max = floor(log(9999) / log(b))
            m_max = min(9, m_max)
            m_max += 1

        for n in range(2, n_max):
            for m in range(2, m_max):
                product = a ** n * b ** m

                if product > 9999:
                    break

                number = int(f'{a}{n}{b}{m}')

                if product == number:
                    print(f'{a} ** {n} * {b} ** {m} = {number}')

