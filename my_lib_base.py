from math import floor
from math import log
from math import log2

def convert_base10_to_base2(n: int) -> int:
    if n == 0:
        return 0

    max_exponent = floor(log2(n))

    # create a copy of n
    rest = int(n)
    n_new_base = 0

    for i in range(max_exponent, -1, -1):
        power = 2 ** i

        if power <= rest:
            n_new_base += 10 ** i
            rest -= power

    return n_new_base

def convert_base10_to_base3(n: int) -> int:
    if n == 0:
        return 0

    base = 3
    max_exponent = floor(log(n, base))

    # create a copy of n
    rest = int(n)
    n_new_base = 0

    for i in range(max_exponent, -1, -1):
        power = base ** i
        factor = rest // power
        n_new_base += factor * 10 ** i
        rest -= factor * power

    return n_new_base

def convert_base10_to_base_n_list(n: int, base: int) -> list:
    if n == 0:
        return [0]

    rest = int(n)
    n_new_base = []

    while rest > 0:
        digit = rest % base
        n_new_base.append(digit)
        rest //= base

    n_new_base.reverse()

    return n_new_base

if __name__ == '__main__':
    for i in range(10):
        result = convert_base10_to_base2(i)
        print(result)

    print()

    for i in range(10):
        result = convert_base10_to_base3(i)
        print(result)

    print()

    base = 2

    for i in range(10):
        result = convert_base10_to_base_n_list(i, base)
        print(result)

    print()

    base = 3

    for i in range(10):
        result = convert_base10_to_base_n_list(i, base)
        print(result)

