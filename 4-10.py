# 100 énigmes mathématiques résolues avec python
# 4.10

# Algorithmic time complexity: O(n ** 2)
# Algorithmic space complexity: O(n)

from pprint import pprint
from timeit import default_timer as timer

# start benchmark
start = timer()

n = 1
count = 0

while True:
    n_aliquot_parts = [1]
    n_aliquot_sum = 0

    # get aliquot parts of n, i.e. proper divisors
    for i in range(2, n // 2 + 1):
        if n % i == 0:
            n_aliquot_parts.append(i)

    # get aliquot sum of n, i.e. sum of all the proper divisors
    for aliquot_part in n_aliquot_parts:
        n_aliquot_sum += aliquot_part

    if n_aliquot_sum != n:
        m = n_aliquot_sum

        m_aliquot_parts = [1]
        m_aliquot_sum = 0

        # get aliquot parts of n, i.e. proper divisors
        for i in range(2, n // 2 + 1):
            if m % i == 0:
                m_aliquot_parts.append(i)

        # get aliquot sum of n, i.e. sum of all the proper divisors
        for aliquot_part in m_aliquot_parts:
            m_aliquot_sum += aliquot_part

        if m_aliquot_sum == n:
            print(f'n={n}')
            print(f'n_aliquot_parts={n_aliquot_parts}')
            print(f'm={m}')
            print(f'm_aliquot_parts={m_aliquot_parts}')
            print()

            count += 1

            if count == 5:
                break

    n += 1

# stop benchmark
end = timer()
duration = end - start
print(f'duration={duration}')

# n=284
# n_aliquot_parts=[1, 2, 4, 71, 142]
# m=220
# m_aliquot_parts=[1, 2, 4, 5, 10, 11, 20, 22, 44, 55, 110]
#
# n=1210
# n_aliquot_parts=[1, 2, 5, 10, 11, 22, 55, 110, 121, 242, 605]
# m=1184
# m_aliquot_parts=[1, 2, 4, 8, 16, 32, 37, 74, 148, 296, 592]
#
# n=2924
# n_aliquot_parts=[1, 2, 4, 17, 34, 43, 68, 86, 172, 731, 1462]
# m=2620
# m_aliquot_parts=[1, 2, 4, 5, 10, 20, 131, 262, 524, 655, 1310]
#
# n=5564
# n_aliquot_parts=[1, 2, 4, 13, 26, 52, 107, 214, 428, 1391, 2782]
# m=5020
# m_aliquot_parts=[1, 2, 4, 5, 10, 20, 251, 502, 1004, 1255, 2510]
#
# n=6368
# n_aliquot_parts=[1, 2, 4, 8, 16, 32, 199, 398, 796, 1592, 3184]
# m=6232
# m_aliquot_parts=[1, 2, 4, 8, 19, 38, 41, 76, 82, 152, 164, 328, 779, 1558, 3116]
#
# duration=4.022335053945426

