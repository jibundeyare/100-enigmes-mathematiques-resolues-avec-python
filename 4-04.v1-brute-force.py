# 4.04

x = 13

while True:
    found = True

    for i in range(2, 13):
        if x % i != 1:
            found = False
            break

    if found:
        break

    x += 13

print(x)

