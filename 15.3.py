N = int(input())

def stepen(N, dva):
    if dva > N:
        return 'NO'
    if N == dva:
        return 'YES'
    dva = dva * 2
    return stepen(N, dva)

print(stepen(N, 2))