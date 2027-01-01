def power(a, b, c):
    if b == 1:
        return a % c

    half = power(a, b // 2, c)

    if b % 2 == 0:
        return (half ** 2) % c
    else:
        return (a * (half ** 2)) % c


a, b, c = map(int, input().split())

print(power(a, b, c))