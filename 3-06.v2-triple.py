# 3.06

# Instead of reviewing all integer numbers, review only multiple of 3 and then verify if the base number multiplied by 3 is equal. 
# Note though that this method does not reduce search time.

# lowest two digits number that is divisible by 3
triple = 12

while True:
    triple_str = str(triple)
    n = int(triple_str[-1:] + triple_str[0:-1])

    if triple == n * 3:
        break

    triple += 3

print(f'n: {n}')
print(f'triple: {triple}')

