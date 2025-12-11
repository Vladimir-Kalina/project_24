# Верхний/нижний регистр: Напишите функцию, которая переводит строку в верхний регистр 
# без .upper()

def my_upper_func(string):
    li = ''
    for i in string:
        if 'a' <= i <= 'z':
            li += chr(ord(i) - 32)
            
        elif 'а' <= i <= 'я':
            li += chr(ord(i) - 32)
            
        elif i == 'ё':
            li+='Ё'    
        else:
            li+=i
            
    return li

print(my_upper_func('haw 1997 Ar you, AsAsA. 2025 Нормально всё?'))




#chr(number) возвращает символ по числовому коду ascii
#ord(char) возвращает числовой код по символу ascii