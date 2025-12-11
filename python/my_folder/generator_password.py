import random

# константы:
digits = '0123456789'
lowercase_letters = 'abcdefghijklmnopqrstuvwxyz'
uppercase_letters = lowercase_letters.upper()
punctuation = '''!@#$%^&*-_'".,?'''
chars = ''

# Входные данные:
avtomatic_value = True if input('Хотите указать условия?(да\нет): ') == 'нет' else False
if avtomatic_value:
    count_password = 3
    len_password = 12
    value_digits = True
    value_low_letters = True
    value_up_letters = True
    value_punctuation = True
    attension_simbol = False
else: 
    count_password = int(input('Введите количество паролей: '))
    len_password = int(input('Длина пароля: '))
    value_digits = True if input('Включать ли цыфры?(да\нет): ') == 'да' else False
    value_low_letters = True if input('Включать ли прописные буквы?(да\нет): ') == 'да' else False
    value_up_letters = True if input('Включать ли ЗАГЛАВНЫЕ буквы?(да\нет): ') == 'да' else False
    value_punctuation = True if input('''Включать ли ! @ # $ % ^ & * - _' " . , ? буквы?(да\нет): ''') == 'да' else False
    attension_simbol =  True if input('Включать ли неоднозначные символы li10oO ?(да\нет): ') == 'нет' else False

def generate_password(*, len, chars):
    password_list = []
    for i in range(len):
        password_list.append(random.choice(chars))
    password = ''.join(password_list)
    return password
    
if value_digits:
    chars += digits
if value_low_letters:
    chars += lowercase_letters
if value_up_letters:
    chars += uppercase_letters
if value_punctuation:
    chars += punctuation
      
if attension_simbol:
   for ch in "l,i,1,0,o,O":
       chars = chars.replace(ch, '')


for i in range(count_password):
    print(generate_password(len=len_password, chars=chars))