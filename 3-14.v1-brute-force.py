# 3.14

limit = 1000000
n = 1
count = 0

while n < limit:
    n_str = str(n)

    if n_str == n_str[::-1]:
        count += 1

        # @debug
        # print(n)

    n += 1

print (f'count: {count}')

