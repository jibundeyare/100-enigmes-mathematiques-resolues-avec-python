# 100 énigmes mathématiques résolues avec python
# 4.08

# Algorithmic time complexity: O(n)
# Algorithmic space complexity: O(1)

from pprint import pprint
from timeit import default_timer as timer

# start benchmark
start = timer()

suffix = '2018'
increment = 2019
accumulator = 0
i = 0

while True:
    accumulator_str = str(accumulator)

    if accumulator_str[-4:] == suffix: 
        print(f'accumulator={accumulator}')
        print(f'i={i}')
        break

    accumulator += increment
    i += 1

# stop benchmark
end = timer()
duration = end - start
print(f'duration={duration}')

# accumulator=852018
# i=422
# duration=0.0006563030183315277

