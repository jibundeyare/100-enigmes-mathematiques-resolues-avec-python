# 3.05

n = 1
digits = ''

while len(digits) < 2018:
    digits += str(n)
    n += 1

result = digits[2018 - 1]

print(digits[0:21], end='')
print('...', end='')
print(digits[-21:])
print(f'last n: {n - 1}')
print(f'result: {result}')

