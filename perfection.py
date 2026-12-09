def mers(n, d):
    if d == 1:
        return 1
    if n % d == 0:# Если n делится на d без остатка, прибавляем d к сумме остальных делителей
        return d + mers(n, d - 1)
    else:#переходим к следующему меньшему делителю
        return mers(n, d - 1)
def bentli(n):
    if n <= 1:#cовершенные числа бывают только больше 1
        return False
    return mers(n, n - 1) == n#сравниваем число с суммой его делителей (начинаем проверку с n - 1)
tislo = int(input("Введите целое положительное число: "))
if bentli(tislo):
    print("True")
else:
    print("False")
