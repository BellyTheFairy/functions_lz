def summ(n):

    sum = 0

    while n > 0:
        numb = n % 10
        sum = sum + numb
        n = n // 10
    return sum


if __name__ == '__main__':
    n = int(input('Привет! Введи любое число '))
    sum = 0
    sum = summ(n)
    print("Сумма цифр равна :", sum)