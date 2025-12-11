# Доступ к символам: Напишите функцию, которая 
# возвращает первый и последний символ строки

def firt_last_char(string: str) -> str:
    result = string[0] + string[-1]
    return result

print(firt_last_char('poooor'))
print(firt_last_char('idfghhho'))
print(firt_last_char('dvfvfvd'))
print(firt_last_char('osdsfrrrrrrrrrrri'))
print(firt_last_char('r ff frf frf f p'))
    