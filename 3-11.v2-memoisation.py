# 3.11

memo = []

def prepare_memo():
    for _ in range(0, 10):
        row = [None for _ in range(0, 9)]
        memo.append(row)

def get_power(n, m):
    if memo[n][m - 1] == None:
        memo[n][m - 1] = n ** m

    return memo[n][m - 1]

prepare_memo()

counter = 0
n = 0

while True:
    n_str = str(n)
    my_sum = 0

    for i in range(0, len(n_str)):
        my_sum += get_power(int(n_str[i]), i + 1)

    my_sum_str = str(my_sum)

    if n_str == my_sum_str:
        print(n)
        counter += 1

        if n > 2427:
            break

    n += 1

print(memo)

