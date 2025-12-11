import random
x = random.randint(1, 100)
print('Добро пожаловать в "ЧИСЛОВУЮ УГАДАЙКУ"')
print('Я загадал число от 1 до 100, а ты угадай!')
while True:
    y = int(input('Введи число: '))
    if y > x:
        print('Меньше')
    elif y <
    x:
        print('Больше')
    else:
        print(f'{y} - Правильно! Я загадал: {x}')
        break