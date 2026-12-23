# [Binomial coefficient - Computing the value of binomial coefficients - Recursive formula](https://en.wikipedia.org/wiki/Binomial_coefficient#Recursive_formula)
def get_binomial_coefficient(n: int, k: int) -> int:
    """n: int is the row, starting from zero
    k: int is the column, starting from zero
    There always is n + 1 columns.
    A row of k elements is the row k - 1.
    """

    if k == 0:
        return 1
    if n == k:
        return 1

    return get_binomial_coefficient(n - 1, k - 1) + get_binomial_coefficient(n - 1, k)

if __name__ == '__main__':
    n = 0
    k = 0
    coefficient = get_binomial_coefficient(n, k)
    print(f'n={n}')
    print(f'k={k}')
    print(f'coefficient={coefficient}')
    print()

    n = 1
    k = 0
    coefficient = get_binomial_coefficient(n, k)
    print(f'n={n}')
    print(f'k={k}')
    print(f'coefficient={coefficient}')
    print()

    n = 1
    k = 1
    coefficient = get_binomial_coefficient(n, k)
    print(f'n={n}')
    print(f'k={k}')
    print(f'coefficient={coefficient}')
    print()

    n = 4
    for k in range(n + 1):
        coefficient = get_binomial_coefficient(n, k)
        print(f'n={n}')
        print(f'k={k}')
        print(f'coefficient={coefficient}')
        print()
