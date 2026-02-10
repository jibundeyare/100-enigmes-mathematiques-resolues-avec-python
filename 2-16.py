# 100 énigmes mathématiques résolues avec python
# 2.16

# Analysis
#
# |----|----|----|
# |  a | 12 |  b |
# |----|----|----|
# |  c |  d |  e |
# |----|----|----|
# |  f |  g |  8 |
# |----|----|----|
#
# Let's put into equation all the cells which a average value.
#
# 12 = (a + b) / 2
# c = (a + f) / 2
# d = (a + 8) / 2
# d = (b + f) / 2
# d = (12 + g) / 2
# d = (c + e) / 2
# e = (b + 8) / 2
# g = (f + 8) / 2
#
# We can isolate some values and find some equalities.
#
# d = (a + 8) / 2
# and
# d = (12 + g) / 2
#
# <=> (a + 8) / 2 = (12 + g) / 2
# <=> a + 8 = 12 + g
# <=> a - g = 12 - 8
# <=> a - g = 4
#
# The equation a - g = 4 is a diophantine equation of the form:
#
# m * x + n * y = p
#
# where m = 1 and n = -1.
#
# The greatest common divisor of the factors m and n is obviously 1.
#
# The sum p = 4 is divisible by 1, so there is at least one solution to
# the equation.
#
# Given that the unknown values a and g are positive integers, some
# obvious solutions to the equation are:
#
# (a, g) = (4, 0)
# (a, g) = (5, 1)
# (a, g) = (6, 2)
# ...
# and so on.
#
# But the problem here is that there's no finite number of solutions.
#
# Maybe we can find a better diophantine equation.
#
# We can also use the values which are located in the corners.
#
# a = 2 * 12 - b
# a = 2 * c - f
# b = 2 * 12 - a
# b = 2 * e - 8
# f = 2 * g - 8
# f = 2 * c - a
# 8 = 2 * g - f
# 8 = 2 * e - b
#
# Let's isolate some values and find some equalities.
#
# a = 2 * 12 - b
# <=> a = 24 - b
# <=> a - 24 = -b
# <=> -a + 24 = b
# <=> 24 - a = b
# <=> b = 24 - a
#
# We have an equality.
#
# b = 24 - a
# and
# b = 2 * e - 8
#
# <=> 24 - a = 2 * e - 8
# <=> 24 + 8 = 2 * e + a
# <=> 32 = 2 * e + a
# <=> a + 2 * e = 32
#
# The equation a + 2 * e = 32 is a diophantine equation of the form:
#
# m * x + n * y = p
#
# where m = 1 and n = 2.
#
# The greatest common divisor of the factors m and n is obviously 1.
#
# The sum p = 32 is divisible by 1, so there is at least one solution to
# the equation.
#
# The sum p = 32 is even and the expression 2 * e is also even.
# This a must also be even.
#
# Given that the unknown values x and y are positive integers, some
# obvious solutions to the equation are:
#
# (a, e) = (0, 16)
# (a, e) = (2, 15)
# (a, e) = (4, 14)
# ...
# (a, e) = (32, 0)
# 
# This time we have a finite number of solutions.
# And not so many of them.
#
# number of solutions = 32 / 2 + 1 = 17
#
# If we have a couple of solution, we can manage to find the rest of the
# missing values.
#
# Let's use the first couple (a, e) = (0, 16).
#
# b = 2 * e - 8
# <=> b = 2 * 16 - 8
# <=> b = 32 - 8
# <=> b = 24
#
# d = (a + 8) / 2
# <=> d = (0 + 8) / 2
# <=> d = 4
#
# d = (c + e) / 2
# <=> 4 = (c + 16) / 2
# <=> 8 = c + 16
# <=> 8 - 16 = c
# <=> -8 = c
# <=> c = -8
#
# We can see that (a, e) = (0, 16) is not the solution because c must
# have a positive value and here it has a negative value.
#
# To find a working solution we have to ensure all values we find are
# positive integers and the constraing of the middle cells being an
# average is respected.
#
# Now let's just write down all the equations to find the values one
# after the other, using the couple (a, e) as a starting point.
#
# b = 2 * e - 8
# d = (a + 8) / 2
#
# d = (c + e) / 2
# <=> 2 * d = c + e
# <=> 2 * d - e = c
# <=> c = 2 * d - e
#
# d = (b + f) / 2
# <=> 2 * d = b + f
# <=> 2 * d - b = f
# <=> f = 2 * d - b
#
# d = (12 + g) / 2
# <=> 2 * d = 12 + g
# <=> 2 * d - 12 = g
# <=> g = 2 * d - 12

# Algorithmic time complexity: O(n ** 2)
# Algorithmic space complexity: O(?)

from pprint import pprint
from timeit import default_timer as timer

# start benchmark
start = timer()

possibilities = [(i, (32 - i) // 2) for i in range(0, 33, 2)]

# @debug
# print(f'{possibilities = }')
# print(f'len(possibilities) = {len(possibilities)}')

def positive_integers_constraint(*numbers):
    for number in numbers:
        if number <= 0 or number != int(number):
            return False

    return True

def middle_cells_constraint(a, b, c, d, e, f, g):
    if (a + b) // 2 != 12:
        return False

    if (c + e) // 2 != d:
        return False

    if (f + 8) // 2 != g:
        return False

    if (a + f) // 2 != c:
        return False

    if (12 + g) // 2 != d:
        return False

    if (b + 8) // 2 != e:
        return False

    if (a + 8) // 2 != d:
        return False

    if (b + f) // 2 != d:
        return False

    return True

for a, e in possibilities:
    b = 2 * e - 8
    d = (a + 8) / 2
    c = 2 * d - e
    f = 2 * d - b
    g = 2 * d - 12

    if middle_cells_constraint(a, b, c, d, e, f, g) \
    and positive_integers_constraint(a, b, c, d, e, f, g):
        print(int(a), 12, int(b))
        print(int(c), int(d), int(e))
        print(int(f), int(g), 8)
        print()

# stop benchmark
end = timer()
duration = end - start
print(f'{duration=}')

# 10 12 14
# 7 9 11
# 4 6 8
#
# 12 12 12
# 10 10 10
# 8 8 8
#
# 14 12 10
# 13 11 9
# 12 10 8
#
# 16 12 8
# 16 12 8
# 16 12 8
#
# 18 12 6
# 19 13 7
# 20 14 8
#
# 20 12 4
# 22 14 6
# 24 16 8
#
# 22 12 2
# 25 15 5
# 28 18 8
#
# duration=0.0004653309988498222

