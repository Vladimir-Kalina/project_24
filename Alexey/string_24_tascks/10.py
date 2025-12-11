# Каждое слово с заглавной: Напишите функцию,
# которая делает первую букву каждого слова заглавной.
def upper_first_char(text:str):
    result = []
    for i in text.split():
        result.append(i[0].upper()+i[1:])
    return ' '.join(result)


print(upper_first_char("ffff ff dfdf ваоаово аава вабллб Рло Рло Олд Old Old of ofof ofofo ofofo"))