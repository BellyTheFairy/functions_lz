r = int(input('Привет! Введи радиус окружности'))
pi = 3.14

def circle(r, pi):

    sq = pi * r ** 2
    len = 2 * pi * r
    return sq, len

def main(r, pi):

    sq, len = circle(r, pi)
    print('Площадь круга равна ', sq)
    print('Длина окружности равна ', len)

if __name__ == '__main__':
    main(r, pi)