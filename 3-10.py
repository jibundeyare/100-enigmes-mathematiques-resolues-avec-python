# 3.10

pairs = []

for i in range(1, 1000):
    # The product of i * j must be 3 digits minimum.
    # If we have tested a * b, there is no need to test b * a,
    # thus j must be greater or equal to i.
    j_min = max(i, 100 // i)

    # The product of i * j must be 3 digits maximum.
    j_max = 999 // i

    for j in range(j_min, j_max):
        my_sum = i + j
        product = i * j

        my_sum_digits = [digit for digit in str(my_sum)]
        product_digits = [digit for digit in str(product)]

        my_sum_digits.sort()
        product_digits.sort()

        if my_sum_digits == product_digits:
            pairs.append([i, j])

            print(f'i: {i}')
            print(f'j: {j}')
            print(f'my_sum: {my_sum}')
            print(f'product: {product}')
            print()

print(pairs)

