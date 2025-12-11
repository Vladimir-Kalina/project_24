# Чередование регистра: Напишите функцию, 
# которая делает буквы в строке чередующимися (AaAa)

#чередуем каждую четную up
#нечетные lou
import timeit

def camel_stile(string):
    index_char = 0
    mutant_str = ''
    for i in string:
        if (index_char & 1) == 1:
            if 'A' <= i <= 'Z' or 'А' <= i <= 'Я':
                mutant_str += chr(ord(i)+32)
            elif i == 'Ё':
                mutant_str += 'ё'
            else:
                mutant_str += i
                
        elif (index_char & 1) == 0:
            if 'a' <= i <= 'z' or 'а' <= i <= 'я':
                mutant_str += chr(ord(i)-32)
            elif i == 'ё':
                mutant_str += 'Ё'    
            else:
                mutant_str += i
        index_char += 1
    return mutant_str

def camel_style_efficient(text):
    """Эффективная версия с использованием встроенных методов"""
    result = []
    
    for index, char in enumerate(text):
        if index % 2 == 0:  # Четные позиции
            result.append(char.upper() if char.isalpha() else char)
        else:  # Нечетные позиции
            result.append(char.lower() if char.isalpha() else char)
    
    return ''.join(result)


z = timeit.timeit(lambda: camel_style_efficient('SaDdASDDAddsaSd  ASD aDads dAa dasd dDAS, ! ! 12334 ФАЫАфоыафафыАШЫФАУЦАЛ ФАВУЦа АУФ УЫАФСВЫ.'), number=10000)

x = timeit.timeit(lambda: camel_stile('SaDdASDDAddsaSd  ASD aDads dAa dasd dDAS, ! ! 12334 ФАЫАфоыафафыАШЫФАУЦАЛ ФАВУЦа АУФ УЫАФСВЫ.'), number=10000)

print(z)
print(x)               
        
                  

