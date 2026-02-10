# 3.09

n_inverted = 12

while True:
    n = int(str(n_inverted)[::-1])

    if n * 4 == n_inverted:
        break

    n_inverted += 4

print(f'n: {n}')
print(f'n_inverted: {n_inverted}')
print(f'{n} * 4 = {n_inverted}')

