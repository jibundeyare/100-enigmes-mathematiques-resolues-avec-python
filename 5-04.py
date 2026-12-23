# 100 énigmes mathématiques résolues avec python
# 5.04 Simplification originale

# Algorithmic time complexity: O(n ** 2)
# Algorithmic space complexity: O(n ** 2)

from my_lib_multiples import get_gcd
from pprint import pprint
from timeit import default_timer as timer

# start benchmark
start = timer()

def simplify_fraction_arithmeticaly(my_fraction: tuple) -> tuple:
    gcd = get_gcd(my_fraction[0], my_fraction[1])

    return (my_fraction[0] // gcd, my_fraction[1] // gcd)

def simplify_fraction_visualy(my_fraction: tuple) -> tuple:
    numerator = my_fraction[0]
    denominator = my_fraction[1]

    for i in range(0, 2):
        for j in range(0, 2):
            # check if same digit is present in the numerator and denominator
            if str(numerator)[i] == str(denominator)[j]:
                # if index is 0, we remove it and keep index 1
                # if index is 1, we remove it and keep index 0
                # this means we can increment the index and keep the remainder of modulo by 2
                numerator = int(str(numerator)[(i + 1) % 2])
                denominator = int(str(denominator)[(j + 1) % 2])

                return (numerator, denominator)

    return None

# generate all fractions with digits in numerator and denominator
my_fractions = []

for numerator in range(10, 100):
    for denominator in range(10, 100):
        if numerator != denominator:
            my_fraction = (numerator, denominator)
            my_fractions.append(my_fraction)

# @debug
# print(my_fractions)

# simplify all fractions
for my_fraction in my_fractions:
    # arithmeticaly
    simplified_fraction1 = simplify_fraction_arithmeticaly(my_fraction)

    # visualy
    simplified_fraction2 = simplify_fraction_visualy(my_fraction)

    if simplified_fraction2 is None:
        continue

    # make sure visualy simplified fractions are also arithmeticaly simplified
    simplified_fraction2 = simplify_fraction_arithmeticaly(simplified_fraction2)

    if simplified_fraction1 == simplified_fraction2:
        print(f"{my_fraction} = {simplified_fraction1} = {simplified_fraction2}")

# stop benchmark
end = timer()
duration = end - start
print(f'duration={duration}')

# (10, 20) = (1, 2) = (1, 2)
# (10, 30) = (1, 3) = (1, 3)
# (10, 40) = (1, 4) = (1, 4)
# (10, 50) = (1, 5) = (1, 5)
# (10, 60) = (1, 6) = (1, 6)
# (10, 70) = (1, 7) = (1, 7)
# (10, 80) = (1, 8) = (1, 8)
# (10, 90) = (1, 9) = (1, 9)
# (16, 64) = (1, 4) = (1, 4)
# (19, 95) = (1, 5) = (1, 5)
# (20, 10) = (2, 1) = (2, 1)
# (20, 30) = (2, 3) = (2, 3)
# (20, 40) = (1, 2) = (1, 2)
# (20, 50) = (2, 5) = (2, 5)
# (20, 60) = (1, 3) = (1, 3)
# (20, 70) = (2, 7) = (2, 7)
# (20, 80) = (1, 4) = (1, 4)
# (20, 90) = (2, 9) = (2, 9)
# (26, 65) = (2, 5) = (2, 5)
# (30, 10) = (3, 1) = (3, 1)
# (30, 20) = (3, 2) = (3, 2)
# (30, 40) = (3, 4) = (3, 4)
# (30, 50) = (3, 5) = (3, 5)
# (30, 60) = (1, 2) = (1, 2)
# (30, 70) = (3, 7) = (3, 7)
# (30, 80) = (3, 8) = (3, 8)
# (30, 90) = (1, 3) = (1, 3)
# (40, 10) = (4, 1) = (4, 1)
# (40, 20) = (2, 1) = (2, 1)
# (40, 30) = (4, 3) = (4, 3)
# (40, 50) = (4, 5) = (4, 5)
# (40, 60) = (2, 3) = (2, 3)
# (40, 70) = (4, 7) = (4, 7)
# (40, 80) = (1, 2) = (1, 2)
# (40, 90) = (4, 9) = (4, 9)
# (49, 98) = (1, 2) = (1, 2)
# (50, 10) = (5, 1) = (5, 1)
# (50, 20) = (5, 2) = (5, 2)
# (50, 30) = (5, 3) = (5, 3)
# (50, 40) = (5, 4) = (5, 4)
# (50, 60) = (5, 6) = (5, 6)
# (50, 70) = (5, 7) = (5, 7)
# (50, 80) = (5, 8) = (5, 8)
# (50, 90) = (5, 9) = (5, 9)
# (60, 10) = (6, 1) = (6, 1)
# (60, 20) = (3, 1) = (3, 1)
# (60, 30) = (2, 1) = (2, 1)
# (60, 40) = (3, 2) = (3, 2)
# (60, 50) = (6, 5) = (6, 5)
# (60, 70) = (6, 7) = (6, 7)
# (60, 80) = (3, 4) = (3, 4)
# (60, 90) = (2, 3) = (2, 3)
# (64, 16) = (4, 1) = (4, 1)
# (65, 26) = (5, 2) = (5, 2)
# (70, 10) = (7, 1) = (7, 1)
# (70, 20) = (7, 2) = (7, 2)
# (70, 30) = (7, 3) = (7, 3)
# (70, 40) = (7, 4) = (7, 4)
# (70, 50) = (7, 5) = (7, 5)
# (70, 60) = (7, 6) = (7, 6)
# (70, 80) = (7, 8) = (7, 8)
# (70, 90) = (7, 9) = (7, 9)
# (80, 10) = (8, 1) = (8, 1)
# (80, 20) = (4, 1) = (4, 1)
# (80, 30) = (8, 3) = (8, 3)
# (80, 40) = (2, 1) = (2, 1)
# (80, 50) = (8, 5) = (8, 5)
# (80, 60) = (4, 3) = (4, 3)
# (80, 70) = (8, 7) = (8, 7)
# (80, 90) = (8, 9) = (8, 9)
# (90, 10) = (9, 1) = (9, 1)
# (90, 20) = (9, 2) = (9, 2)
# (90, 30) = (3, 1) = (3, 1)
# (90, 40) = (9, 4) = (9, 4)
# (90, 50) = (9, 5) = (9, 5)
# (90, 60) = (3, 2) = (3, 2)
# (90, 70) = (9, 7) = (9, 7)
# (90, 80) = (9, 8) = (9, 8)
# (95, 19) = (5, 1) = (5, 1)
# (98, 49) = (2, 1) = (2, 1)
# duration=0.09348184600821696

