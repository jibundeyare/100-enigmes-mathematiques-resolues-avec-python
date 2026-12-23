def get_gcd(a: int, b: int) -> int:
    """Computes the greatest common divisor"""
    if a == 0 and b == 0:
        raise ValueError("a = 0 and b = 0 given")
    elif a == 0:
        return b
    elif b == 0:
        return a

    m = max(a, b)
    n = min(a, b)
    rest = float('+inf')

    while rest > 0:
        rest = m - n

        m = max(rest, n)
        n = min(rest, n)

    return m

def get_lcm(a: int, b: int) -> int:
    """Computes the Least common multiple"""
    return a * b // get_gcd(a, b)

if __name__ == '__main__':
    result = get_gcd(16, 20)
    print(result)

    result = get_lcm(16, 20)
    print(result)

