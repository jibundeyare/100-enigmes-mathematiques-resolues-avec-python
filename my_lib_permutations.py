# permutations

from typing import Iterator

def get_permutations(items: list) -> Iterator[list]:
    indexes = {i: 0 for i in range(len(items))}
    # let cursor point to last index
    cursor = len(items) - 1

    finished = False
    permutations = []

    while not finished:
        choices = list(items)
        permutation = []

        for i in range(len(items)):
            index = indexes[i]
            item = choices[index]
            permutation.append(item)
            choices = choices[:index] + choices[index + 1:]

        # get result
        yield permutation

        while True:
            # increment index
            indexes[cursor] += 1

            # check if the index is out of range
            if indexes[cursor] == len(items) - cursor:
                # index is out of range
                # reset index to zero
                indexes[cursor] = 0
                # make cursor point to previous index
                cursor -= 1
            else:
                # index is not out of range
                # continue generating permutations
                break

            if cursor < 0:
                # finished searching all possible permutations
                # end loop
                finished = True
                break

        # let cursor point to last index
        cursor = len(items) - 1

if __name__ == '__main__':
    items = [i for i in range(1, 4)]

    for permutation in get_permutations(items):
        print(permutation)

    print()

    items = [i for i in range(1, 6)]

    for permutation in get_permutations(items):
        print(permutation)

