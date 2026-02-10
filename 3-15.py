# 3.15

# precompute powers of 4
powers = {}

for i in range(0, 10):
    powers[i] = 4 ** i

n = 0

while True:
    n_str = str(n)
    my_sum = 0

    for digit in n_str:
        my_sum += powers[int(digit)]

    if n == my_sum:
        print(n)

        if n > 4624:
            break

    n += 1

