# 3.07

from my_lib_base import convert_base10_to_base2
from my_lib_base import convert_base10_to_base3

def is_palindrome(n: int) -> bool:
    n_str = str(n)

    if n_str == n_str[::-1]:
        return True
    else:
        return False

# for n in range(0, 20):
#     n_base2 = convert_base10_to_base2(n)
#     print(f'base2: {n} -> {n_base2}')
# 
# for n in range(0, 20):
#     n_base3 = convert_base10_to_base3(n)
#     print(f'base3: {n} -> {n_base3}')
# 
# n = 1
# result = is_palindrome(n)
# print(f'is_palindrome({n}) = {result}')
# 
# n = 10
# result = is_palindrome(n)
# print(f'is_palindrome({n}) = {result}')
# 
# n = 11
# result = is_palindrome(n)
# print(f'is_palindrome({n}) = {result}')

n = 2
result = False
while True:
    n_base2 = convert_base10_to_base2(n)
    n_base3 = convert_base10_to_base3(n)

    if is_palindrome(n_base2) and is_palindrome(n_base3):
        break

    n += 1

print(f'n: {n}')
print(f'n_base2: {n_base2}')
print(f'n_base3: {n_base3}')

