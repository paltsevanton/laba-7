def is_prime(chislo):
    for x in range(2, chislo // 2 + 1):
        if chislo % x == 0:
            return False
    return True

while True:
    try:
        n = int(input('Введите четное число n большее 2: '))
        if n < 2:
            print('Ошибка: n должно быть больше 2')
            continue
        print("Число n:", n)
        break
    except ValueError:
        print('Ошибка: n должно быть четным числом большим 2')

for i in range(1, n):
    if is_prime(i):
        if is_prime(n - i):
            print('Гипотеза Гольдбаха выполняется')
            print('Число представляется в виде суммы двух простых чисел',i, 'и',n-i)
            break
else:
    print('Гипотеза Гольдбаха не выполняется')