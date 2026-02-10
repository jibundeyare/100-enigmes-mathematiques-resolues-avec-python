# 4.04

# Let x be the number of soldiers
#
# 2a + 1 = x
# 3b + 1 = x
# 4c + 1 = x
# ...
# 12k + 1 = x
# 13l = x
#
# This means we are looking for an integer that is divisible by 2, 3, 4, ... and 12
# and when added 1 is also divisible by 13.
#
# y = x - 1
# 2a = y
# 3b = y
# 4c = y
# ...
# 12k = y
# 13l = y + 1
#
# Let's find an integer that is divisible by 2, 3, 4, ... and 12.
# 2 * 2 * 2 * 3 * 3 * 5 * 7 * 11 = 27720
#
# 27720 is divisible by 2
# 27720 is divisible by 3
# 27720 is divisible by 4 because 2 * 2 = 4
# 27720 is divisible by 5
# 27720 is divisible by 6 because 2 * 3 = 6
# 27720 is divisible by 7
# 27720 is divisible by 8 because 2 * 2 * 2 = 8
# 27720 is divisible by 9 because 3 * 3 = 9
# 27720 is divisible by 10 because 2 * 5 = 10
# 27720 is divisible by 11
# 27720 is divisible by 12 because 2 * 2 * 3 = 12
#
# So 27720 is the smallest integer divisible by 2, 3, 4, ... and 12
#
# Let's find if added 1, it is divisible by 13.
# (27720 + 1) % 13 != 0
#
# 27720 * 2 = 55440 is the second smallest integer divisible by 2, 3, 4, ... and 12
# (55440 + 1) % 13 != 0
#
# 27720 * 3 = 83160 is the third smallest integer divisible by 2, 3, 4, ... and 12
# (83160 + 1) % 13 = 0
#
# We've found the number of soldiers.
#
# 83161 is divisible by 13
# and (83161 - 1) is divisible by 2, 3, 4, ... and 12

