# Подсчет вхождений: Напишите функцию, которая считает, сколько раз
# символ 'a' встречается в строке

def patern_counter(string, value):
    check = 0
    for i in string:
        if i == value:
            check += 1
                    
    return check


hhh = 'asdfghjkla1sdfghkl fdjs1ah dfaskdjh sadf hs df hsadfk'


res = patern_counter(hhh, '1')

print(res)