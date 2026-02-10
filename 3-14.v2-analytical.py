# 3.14

# analytical

# pattern_a
# 1 digit
# 0, 1, ..., 9
# -> 10
#
# pattern_b
# two digits
# 00, 11, 22, ..., 99
# -> 10
#
# pattern_c
# 3 digits
# 101, 111, ..., 191, 202, 212, ..., 292, ..., 909, 919, ..., 999
# 1pattern_a1, 2pattern_a2, ..., 9pattern_a9
# -> 9 * 10 = 90
#
# pattern_d
# 4 digits
# 1001,1111, ..., 1991, ..., 9999
# 1pattern_b1, 2pattern_b2, ..., 9pattern_b9
# -> 9 * 10 = 90
#
# pattern_e
# 5 digits
# 10001, 10101, ..., 11011, 11111, ..., 99999
# 10pattern_a01, 20pattern_a02, ..., 90pattern_a09
# -> 9 * 10 = 90
# 1pattern_c1, 2pattern_c2, ..., 9pattern_c9
# -> 9 * 90 = 810
# => 90 + 810 = 900
#
# pattern_f
# 6 digits
# 100001, 101101, ..., 110011, 111111, ..., 999999
# 10pattern_b01, 20pattern_b02, ..., 90pattern_b09
# -> 9 * 10 = 90
# 1pattern_d1, 2pattern_d2, ..., 9pattern_d9
# -> 9 * 90 = 810
# => 90 + 810 = 900
#
# pattern_g
# 7 digits
# 1pattern_e1, 2pattern_e2, ..., 9pattern_e9
# -> 9 * 900 = 8100
# 10pattern_c01, 20pattern_c02, ..., 90pattern_c09
# -> 9 * 90 = 810
# 100pattern_a001, 200pattern_a002, ..., 900pattern_a009
# -> 9 * 10 = 90
# => 8100 + 810 + 90 = 9000
#
# pattern_h
# 8 digits
# 1pattern_f1, 2pattern_f2, ..., 9pattern_f9
# -> 9 * 900 = 8100
# 10pattern_d01, 20pattern_d02, ..., 90pattern_d09
# -> 9 * 90 = 810
# 100pattern_b001, 200pattern_b002, ..., 900pattern_b009
# -> 9 * 10 = 90
# => 8100 + 810 + 90 = 9000
#
# count(6 digits) =
# count(pattern_a)
# + count(pattern_b)
# + count(pattern_c)
# + count(pattern_d)
# + count(pattern_e)
# + count(pattern_f)
# - count(0, 00)
#
# count = 10 + 10 + 90 + 90 + 90 + 810 + 90 + 810 - 2
# count = 1998
#
# count(8 digits) =
# count(pattern_a)
# + count(pattern_b)
# + count(pattern_c)
# + count(pattern_d)
# + count(pattern_e)
# + count(pattern_f)
# + count(pattern_g)
# + count(pattern_h)
# - count(0, 00)
#
# count = 10 + 10 + 90 + 90 + 90 + 810 + 90 + 810 + 90 + 810 + 8100 + 90 + 810 + 8100 - 2
# count = 19998

# generalization
# count(n digits palindrome)
# = 9 * count(n - 2 digits palindrome)
# + 9 * count(n - 4 digits palindrome)
# + ...
# + 9 * count(2 or 1 digit palindrome)

memo = {}

def count_palindrome(n):
    if n == 2:
        return 10
    elif n == 1:
        return 10

    # use memo if available
    if n in memo:
        return memo[n]

    m = n - 2
    count = 0

    while m > 0:
        count += 9 * count_palindrome(m)
        m -= 2

    # add new data to memo
    memo[n] = count

    return count

limit = 100
my_sum = 0
count = 0

for digits in range(1, limit):
    count = count_palindrome(digits)
    my_sum += count
    print(f'digits: {digits}')
    print(f'count: {count}')
    print(f'my_sum: {my_sum}')
    print()

# subtract '0' because we are only counting positive integers
# subtract '00' because it the same value as '0'
my_sum -= 2
print(f'my_sum: {my_sum}')

