# Генератор паролей: Напишите функцию, которая генерирует случайный 
# пароль заданной длины из букв, цифр и спецсимволов.
import random

def gen_password():
    len_pass = int(input('len_pass:  '))
    add_numbers = True if input('numbers? y/n :  ') == 'y' else False
    add_simbol = True if input('simbol? y/n :  ') == 'y' else False
    add_letters = True if input('letters? y/n :  ') == 'y' else False

    list_numbers = list('1234567890')
    list_simbols = list('!@#$%^&*_+-=;:,.<>?')
    list_letters = list('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')

    my_list = list()

    if add_letters:
        my_list += list_letters

    if add_numbers:
        my_list += list_numbers

    if add_simbol:
        my_list += list_simbols

    return ''.join(random.choices(my_list, k=len_pass))


print(gen_password())
    