# Срез строки: Напишите функцию, которая возвращает 
# подстроку с 3-го по 5-й символ (индексация с 0)

def podstroka(my_str:str, start_i:int=2, end_i:int=5) -> str:
    return my_str[start_i:end_i]


print(podstroka('fjfjfjfj'))
print(podstroka('asdfsadf'))
print(podstroka('adfssfd'))
print(podstroka('ewewewe'))
print(podstroka('ggghjk'))