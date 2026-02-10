# 100 énigmes mathématiques résolues avec python
# 3.03

# Algorithmic time complexity: O(n ** 2)
# Algorithmic space complexity: O(?)

from pprint import pprint
from timeit import default_timer as timer

# start benchmark
start = timer()

def get_digits(n: int) -> list[str]:
    digits = []
    n_str = str(n)

    for digit in n_str:
        if digit not in digits:
            digits.append(digit)

    digits.sort()

    return digits

double = 0

while True:
    double += 2
    # right bit shifting by 1 is equivalent to division by 2
    # ">> 1" is equivalent to "// 2"
    n = double >> 1

    n_digits = get_digits(n)
    double_digits = get_digits(double)

    if n_digits == double_digits:
        print(f'n = {n}')
        print(f'{n} * 2 = {double}')
        break

# stop benchmark
end = timer()
duration = end - start
print(f'{duration=}')

