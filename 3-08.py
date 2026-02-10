# 3.07

# This problem can be solved using dynamic programming.

result = [i for i in range(1, 10)]
queue = list(result)

while queue:
    n = queue.pop(0)

    for i in range(1, 10):
        n_str = str(n)

        if i < int(n_str[0]):
            new_n = int(str(i) + n_str)
            result.append(new_n)
            queue.append(new_n)

result.sort()

print(result)
print(f'len: {len(result)}')

