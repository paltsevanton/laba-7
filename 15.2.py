def is_prime(chislo):
    for x in range(2, chislo // 2 + 1):
        if chislo % x == 0:
            return False
    return True

n = int(input())

for i in range(1, n):
    if is_prime(i):
        if is_prime(n - i):
            print('Выполняется')
            print(i, n-i)
            break
else:
    print('Не выполняется')