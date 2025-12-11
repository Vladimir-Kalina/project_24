# Только буквы: Напишите функцию, которая проверяет, состоит ли строка только из букв.

def char_check(string:str):
    if not string:
        return False
    elif type(string) != str:
        return False
    # Английские буквы
    english = list('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')

    # Русские буквы
    russian = list('АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцчшщъыьэюя')

    # Все вместе
    check = english + russian

    for i in string:
        if i not in check:
            return False
    return True

def char_check2(string):
    if not string or not isinstance(string, str):
        return False
    check = set('АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцчшщъыьэюяabcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
    return all(i in check for i in string)

print(char_check(''))
print(char_check(434))
print(char_check(True))
print(char_check('lkjhлдор7'))
print(char_check('длорasdfgFFF'))

print('='*100)

print(char_check2(''))
print(char_check2(434))
print(char_check2(True))
print(char_check2('lkjhлдор7'))
print(char_check2('длорasdfgFFF'))