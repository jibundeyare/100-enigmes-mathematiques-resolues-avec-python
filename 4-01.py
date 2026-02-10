# 4.01

from my_lib_permutations import get_permutations

digits = [i for i in range(1, 10)]

for permutation in get_permutations(digits):
    # convert list of digits to int
    n = 0

    for i, digit in enumerate(permutation):
        n += digit * 10 ** (len(digits) - (i + 1))

    found = True

    for i in range(0, 9):
        m = n // 10 ** i

        if m % (10 - (i + 1)) != 0:
            found = False
            break

    if found:
        print(f'found: {n}')

