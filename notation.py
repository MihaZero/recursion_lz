def mers (nomer):#функция,которая превращает остаток от 0 до 15 в символ
    if nomer == 10:
        return "A"
    elif nomer == 11:
        return "B"
    elif nomer == 12:
        return "C"
    elif nomer == 13:
        return "D"
    elif nomer == 14:
        return "E"
    elif nomer == 15:
        return "F"
    else:
        return str(nomer)#если остаток от 0 до 9,то превращаем число в строку,чтобы можно было потом все сложить с символом
def bentli(tislo, sistema):
    if tislo < 0:
        return "вы ввели отрицательное число"
    if tislo < sistema:#если число меньше основания, переводим его в символ и возвращаем
        return mers(tislo)
    ostatok = tislo % sistema#если число больше введенной системы,то делим нацело и приклеиваем справа символ остатка
    return bentli(tislo // sistema, sistema) + mers(ostatok)
rf= int(input("Введите целоле положительное число: "))
c = int(input("Введите основание системы счисления (от 2 до 16): "))
if 2 <= c <= 16:
    corvet = bentli(rf,c)
    print(f"Результат: число {rf} в {c}-ричной системе = {corvet}")
else:
    print("Основание системы счисления должно быть от 2 до 16.")
