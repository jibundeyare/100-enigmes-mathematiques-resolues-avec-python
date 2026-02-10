# 3.12

def get_inverted(n):
    return int(str(n)[::-1])

def is_palindrome(n):
    n_str = str(n)

    if n_str == n_str[::-1]:
        return True

    return False

n = 10

while True:
    failed = False
    m = int(n)

    for i in range(0, 10):
        m = m + get_inverted(m)

        if i < 9 and is_palindrome(m):
            failed = True

    if not is_palindrome(m):
        failed = True

    if not failed:
        print(n)
        break

    n += 1

