# Начинается с подстроки: Напишите функцию, 
# которая проверяет, начинается ли строка с "Hello

def hello_check(string):
    if not string or not isinstance(string, str) or len(string) < 5:
        return False
    
    check = 'Hello'
    if string[:5] != check:
        return False
    return True


print(hello_check(''))
print(hello_check(42))
print(hello_check('Hello, world'))
print(hello_check('hello hello'))
print(hello_check('dffddd'))
print(hello_check('hell'))