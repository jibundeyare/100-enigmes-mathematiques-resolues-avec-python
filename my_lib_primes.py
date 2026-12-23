def prime_sieve_dict(n: int) -> dict:
    """Erathostenes' prime sieve algorithm"""

    numbers = {i: True for i in range(n + 1)}
    numbers[0] = False
    numbers[1] = False

    for i in range(2, n + 1):
        if not numbers[i]:
            continue

        for j in range(i + i, n + 1, i):
            numbers[j] = False

    return numbers

def prime_sieve_list(n: int) -> list:
    """Erathostenes' prime sieve algorithm"""

    numbers = {i: True for i in range(n + 1)}
    numbers[0] = False
    numbers[1] = False

    for i in range(2, n + 1):
        if not numbers[i]:
            continue

        for j in range(i + i, n + 1, i):
            numbers[j] = False

    return [key for key, value in numbers.items() if value]

def is_prime(n: int) -> bool:
    if n == 1:
        return False
    elif n == 2:
        return True
    elif n % 2 == 0:
        return False

    divisor = 3
    limit = n ** (1 / 2) + 1

    while divisor < limit:
        if n % divisor == 0:
            return False

        divisor += 2

    return True

def is_divisible(dividend: int, divisor: int) -> bool:
    my_sum = 0

    while my_sum < dividend:
        my_sum += divisor

        if dividend == my_sum:
            return True

    return False

def get_primes(limit: int) -> list:
    primes = [2]
    n = 3

    while n <= limit:
        is_prime = True

        for prime in primes:
            if n % prime == 0:
                is_prime = False
                break

        if is_prime:
            primes.append(n)

        n += 2

    return primes

def get_primes_set(limit: int) -> set:
    primes = {2}
    n = 3

    while n <= limit:
        is_prime = True

        for prime in primes:
            if n % prime == 0:
                is_prime = False
                break

        if is_prime:
            primes.add(n)

        n += 2

    return primes

def get_primes_slow(limit: int) -> list:
    primes = [2]
    dividend = 3

    while dividend <= limit:
        divisor = 3

        while divisor <= dividend:
            if dividend % divisor == 0:
                if divisor not in primes:
                    primes.append(divisor)

                break
            divisor += 2
        dividend += 2

    return primes

def get_prime_factors(n: int, primes: list) -> dict:
    prime_factors = {}

    for prime in primes:
        while n % prime == 0:
            if prime not in prime_factors:
                prime_factors[prime] = 1
            else:
                prime_factors[prime] += 1

            n /= prime

    return prime_factors

if __name__ == '__main__':
    result = is_divisible(3, 2)
    print(result)

    result = is_divisible(4, 2)
    print(result)

    primes = get_primes(100)
    print(primes)

    primes = prime_sieve_dict(100)
    print(primes)

    primes = prime_sieve_list(100)
    print(primes)
