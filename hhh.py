chislo1 = int(input('Введите первое число: '))
pogreshnost1 = int(input('Введите его абсолютную погрешность: '))

def summa(chislo1, chislo2, pogreshnost1, pogreshnost2):
    result = chislo1 + chislo2
    abs_pogr = pogreshnost1 + pogreshnost2
    return result, abs_pogr

def minus(chislo1, chislo2, pogreshnost1, pogreshnost2):
    result = chislo1 - chislo2
    abs_pogr = pogreshnost1 + pogreshnost2
    return result, abs_pogr

def umnozhenie(chislo1, chislo2, pogreshnost1, pogreshnost2):
    result = chislo1 * chislo2
    abs_pogr = chislo1 * pogreshnost2 + chislo2 * pogreshnost1
    return result, abs_pogr

def delenie(chislo1, chislo2, pogreshnost1, pogreshnost2):
    result = chislo1 / chislo2
    abs_pogr = (chislo1 * pogreshnost2 + chislo2 * pogreshnost1) / chislo2 ** 2
    return result, abs_pogr

def stepen(chislo1, pogreshnost1):
    n = int(input('Введите степень: '))
    result = chislo1 ** n
    abs_pogr = n * chislo1**(n - 1) * pogreshnost1
    return result, abs_pogr

def koren(chislo1, pogreshnost1):
    n = int(input('Введите степень корня: '))
    result = chislo1 ** (1/n)
    abs_pogr = pogreshnost1 / (n * (chislo1**(n-1))**(1/n))
    return result, abs_pogr

while True:
    userpick = int(input(':::::::::::::::::: MENU ::::::::::::::::::\n' \
    'Выберите действие:\n' \
    '1. Сложить числа и их погрешности;\n' \
    '2. Вычесть из первого числа второе число (+ абсолютная погрешность);\n' \
    '3. Перемножить числа (+ абсолютная погрешность);\n' \
    '4. Разделить числа (+ абсолютная погрешность);\n' \
    '5. Возвести первое число в степень второго (+ абсолютная погрешность);\n' \
    '6. Вычислить корень числа;\n' \
    '0. Выход.\n' \
    'Ваш выбор: '))
    
    if userpick == 1:
        chislo2 = int(input('Введите второе число: '))
        pogreshnost2 = int(input('Введите его абсолютную погрешность: '))
        result, pogr = summa(chislo1, chislo2, pogreshnost1, pogreshnost2)
        print(f'Результат: {result}, Абсолютная погрешность: {pogr}')
        
    elif userpick == 2:
        chislo2 = int(input('Введите второе число: '))
        pogreshnost2 = int(input('Введите его абсолютную погрешность: '))
        result, pogr = minus(chislo1, chislo2, pogreshnost1, pogreshnost2)
        print(f'Результат: {result}, Абсолютная погрешность: {pogr}')
        
    elif userpick == 3:
        chislo2 = int(input('Введите второе число: '))
        pogreshnost2 = int(input('Введите его абсолютную погрешность: '))
        result, pogr = umnozhenie(chislo1, chislo2, pogreshnost1, pogreshnost2)
        print(f'Результат: {result}, Абсолютная погрешность: {pogr}')
        
    elif userpick == 4:
        chislo2 = int(input('Введите второе число: '))
        pogreshnost2 = int(input('Введите его абсолютную погрешность: '))
        if chislo2 != 0:
            result, pogr = delenie(chislo1, chislo2, pogreshnost1, pogreshnost2)
            print(f'Результат: {result}, Абсолютная погрешность: {pogr}')
        else:
            print('Ошибка: деление на ноль!')
            
    elif userpick == 5:
        result, pogr = stepen(chislo1, pogreshnost1)
        print(f'Результат: {result}, Абсолютная погрешность: {pogr}')
        
    elif userpick == 6:
        result, pogr = koren(chislo1, pogreshnost1)
        print(f'Результат: {result}, Абсолютная погрешность: {pogr}')
        
    elif userpick == 0:
        print('Byeeee')
        break
        
    else:
        print('Некорректное число выбрал, бро')




    
        
        
    