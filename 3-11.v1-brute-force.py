# 3.11

counter = 0
n = 1

while True:
    n_str = str(n)
    my_sum = 0

    for i in range(0, len(n_str)):
        my_sum += int(n_str[i]) ** (i + 1)

    my_sum_str = str(my_sum)

    if n_str == my_sum_str:
        print(n)
        counter += 1

        if n > 2427:
            break

    n += 1

