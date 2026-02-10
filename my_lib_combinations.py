# combinations

from collections import deque
from typing import Iterator
from my_lib_base import convert_base10_to_base_n_list

def _prepend_zeros(my_list: deque, size: int) -> deque:
    for i in range(size - len(my_list)):
        my_list.appendleft(0)

def get_combinations(items: list) -> Iterator[list]:
    # total number of combinations without repetition
    count = 2 ** len(items)
    base = 2

    # start at 1, exclude the no combination ensemble
    for i in range(1, count):
        combination = []
        switches = deque(convert_base10_to_base_n_list(i, base))
        _prepend_zeros(switches, len(items))

        for item, switch in zip(items, switches):
            if switch == 1:
                combination.append(item)

        yield combination

if __name__ == '__main__':
    items = [i for i in range(1, 4)]

    for combination in get_combinations(items):
        print(combination)

    print()

    items = [i for i in range(1, 6)]

    for combination in get_combinations(items):
        print(combination)

