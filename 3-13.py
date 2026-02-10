# 3.13

for base in range(1, 10):
    n = 0

    while True:
        power = base ** n
        n_str = str(n)
        power_str = str(power)

        # @debug
        # print(n_str)
        # print(power_str)
        # print(power_str[-len(n_str):])
        # print()

        if power_str[-len(n_str):] == n_str:
            print(f'{base} ** {n} = {power}')
            break

        n += 1

