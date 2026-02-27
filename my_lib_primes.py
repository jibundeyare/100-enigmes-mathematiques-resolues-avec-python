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

