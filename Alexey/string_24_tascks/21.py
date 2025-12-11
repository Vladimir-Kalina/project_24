# Подсчет всех символов: Напишите функцию, которая возвращает словарь 
# с количеством каждого символа в строке

def friquanci_char(my_string) -> dict:
    check = ''.join(my_string.lower().split())
    result ={}
    for i in check:
        if result.get(i) == None:
            result[i] = 1
        else:
            result[i] += 1
    return result

print(friquanci_char('dfhsdasoiqweruqhnfojdnfckjabireulaiwhfha  asfhaksjfn uioewr qf4  23 42389 hdfsla;n/.,z/\ asdfjksafjajf;lkfhjlkahjf;ah'))