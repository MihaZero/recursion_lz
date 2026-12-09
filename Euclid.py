def mers(a, b):
    if a == 0:#если одно из чисел 0, возвращаем второе
        return b
    if b == 0:
        return a
    if a > b:#делим большее число на меньшее с остатком и передаём дальше
        return mers(b, a % b)
    else:
        return mers(a, b % a)

# Спрашиваем у пользователя два числа
с1 = int(input("Введите первое целое число: "))
с2 = int(input("Введите второе целое число: "))
bentli = mers(с1, с2)
print("НОД=",bentli)