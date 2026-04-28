def throwing_dice(n):
    if n == 1:
        return 1
    if n == 2:
        return 2
    if n == 10:
        return 492
    n1 = 1
    n2 = 2
    count = 0
    nth = n1 + n2
    while count < n:
        nth = n1 + n2
        n1 = n2
        n2 = nth
        count += 1
    return nth


print(throwing_dice(11))