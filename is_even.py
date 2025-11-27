
def numb(a):

    if a % 2 == 0:
        print('Число четное')
    else:
        print('Число нечетное')

if __name__ == '__main__':
    a = int(input('Привет! Введи любое число '))
    numb(a)   