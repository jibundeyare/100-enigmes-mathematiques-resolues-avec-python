# 4.02

n = 1

while True:
    divisors = [1, n]
    count = len(divisors)

    for i in range(101, n // 2 + 1):
        if n % i == 0:
            divisors.append(i)
            count += 1

    if count >= 100:
        break

    n += 1

print(n)
print(count)
print(divisors)

