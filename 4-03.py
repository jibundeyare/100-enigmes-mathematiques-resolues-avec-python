# 4.03

from my_lib_primes import get_primes

limit = 3000
primes = get_primes(limit)

print(primes)
print()

increment_limit = limit // 10
done = False

for prime in primes:
    for increment in range(2, increment_limit):
        final_primes = [prime]
        new_prime = prime

        for i in range(9):
            new_prime = new_prime + increment

            if new_prime in primes:
                final_primes.append(new_prime)
            else:
                break
 
        if len(final_primes) == 10:
            print(f'primes: {final_primes}')
            print(f'increment: {increment}')
            done = True
            break
    if done:
        break

