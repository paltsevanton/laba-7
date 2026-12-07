while True:
    try:
        N = int(input('Введите натуральное число N: '))
        if N < 1:
            print('Ошибка: N должно быть натуральным числом')
            continue
        print("Число N:", N)
        break
    except ValueError:
        print('Ошибка: N должно быть натуральным числом')

def stepen(N, dva=2):
    if dva > N:
        return 'NO'
    if N == dva:
        return 'YES'
    dva = dva * 2
    return stepen(N, dva)

print(stepen(N))