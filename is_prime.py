def prime(a):
    if a % 2 == 0 or a % 3 == 0 or a % 5 == 0:
        print('Число не простое')
    else:
        print('Число простое')

if __name__ == '__main__':
    a = int(input('Привет! Введи любое число '))
    prime(a)