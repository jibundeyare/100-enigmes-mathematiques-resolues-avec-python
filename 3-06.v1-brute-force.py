# 3.06

n = 10

while True:
    n_str = str(n)
    triple = int(n_str[1:] + n_str[0])

    if triple == n * 3:
        break

    n += 1

print(f'n: {n}')
print(f'triple: {triple}')

