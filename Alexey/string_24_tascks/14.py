# Только цифры: Напишите функцию, которая проверяет, состоит ли строка только из цифр

def integer_check(string):
    if not string:
        return False
    elif type(string) == int:
        return True
    elif type(string) == float:
        return True
    check = [str(i) for i in range(10)]
    for i in string:
        if i not in check:
            return False
    return True


print(integer_check('2323r'))
print(integer_check('325326'))
print(integer_check('0'))
print(integer_check(''))
print(integer_check('sssda'))
print(integer_check(5454))
print(integer_check(34.43))
print(integer_check(0o10100110))
