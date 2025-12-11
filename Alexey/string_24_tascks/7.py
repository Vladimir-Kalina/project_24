# Замена символов: Напишите функцию, которая заменяет 
# все пробелы в строке на "_"

def replace_char(string:str, old_char:str=' ', new_char:str='_') -> str:
    new_string = list(string)
    index_char = 0
    if old_char == ' ' and new_char == '_':
        new_string = '_'.join(string.split())
    else:
        for i in new_string:
            if i == old_char:
                    new_string[index_char] = new_char
            index_char += 1
        new_string = ''.join(new_string)
    return new_string


result = replace_char("djdjdjdj fff f f f f f f", new_char='x', old_char="f")
print(result)