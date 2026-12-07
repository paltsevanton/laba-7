from math import *

k = []
P = 0
A = 0
# B = 0
# C = 0

def Power1(A, B):
    if A <= 0:
        return 0
    Ab = exp(B*log(A))
    return Ab

while True:
    try:
        P = str(input('Введите число P (оставьте пустым, чтобы закончить ввод): '))
        if P == '':
            break
        else:
            P = float(P)
        print("число P:", P)
        break
    except ValueError:
        print('Ошибка: P должно быть числом')

if P != '':
    while True:
        try:
            A = str(input('Введите число A (оставьте пустым, чтобы закончить ввод): '))
            if A == '':
                break
            else:
                A = float(A)
            print("число A:", A)
            k.append(A)
            break
        except ValueError:
            print('Ошибка: A должно быть числом')

    if A != '':
        while True:
            try:
                B = str(input('Введите число B (оставьте пустым, чтобы закончить ввод): '))
                if B == '':
                    break
                else:
                    B = float(B)
                print("число B:", B)
                k.append(B)
                break
            except ValueError:
                print('Ошибка: B должно быть числом')

        if B != '':
            while True:
                try:
                    C = str(input('Введите число C (оставьте пустым, чтобы закончить ввод): '))
                    if C == '':
                        break
                    else:
                        C = float(C)
                    print("число C:", C)
                    k.append(C)
                    break
                except ValueError:
                    print('Ошибка: C должно быть числом')
    else:
        print('Недостаточно аргументов для возведения чисел в степень')
else:
    print('Недостаточно аргументов для возведения чисел в степень')

for i in k:
    if i != '':
        print(f'Число {i} в степени {P}:',Power1(i, P))
