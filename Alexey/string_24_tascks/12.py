# Удаление лишних пробелов: Напишите функцию, которая удаляет лишние пробелы 
# в начале и конце строки (аналог .strip())

def stripper(my_string, del_char=' '):
    if not my_string:
        return my_string
    
    list_string = my_string
    
    if list_string[0] != del_char and list_string[-1] != del_char:
        return list_string
    
    if list_string and list_string[0] == del_char  :
        list_string = list_string[1:]
    if list_string and list_string[-1] == del_char  :
        list_string = list_string[:-1]
    return stripper(my_string=''.join(list_string))
        
print(stripper(my_string='   jlkjlk                             '))
print(stripper(my_string='_jkjk  dfkdj  dfdf__---__'))
print(stripper(my_string='             '))
print(stripper(my_string='        _1_                 '))
print(stripper(my_string='df'))
print(stripper(my_string=''))
    

def interactiv_stripper(string, del_char=' '):
    if not string:
        return string
    
    start = 0
    end = len(string) - 1
    
    while end >= start and string[start] == del_char:
        start += 1
    
    while end >= start and string[end] == del_char:
        end -= 1 
        
    return string[start:end+1]\
        
print('='*100)       
print(interactiv_stripper(string='   jlkjlk                             '))
print(interactiv_stripper(string='_jkjk  dfkdj  dfdf__---__'))
print(interactiv_stripper(string='                 '))
print(interactiv_stripper(string='        _1_                 '))
print(interactiv_stripper(string='df'))
print(interactiv_stripper(string=''))
