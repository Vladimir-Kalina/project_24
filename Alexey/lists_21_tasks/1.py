#1 Сумма элементов: Напишите функцию, которая возвращает сумму всех чисел в списке.
# lstlst = [1, 11, -15, 100]
# def summator_list_value(list_s:list) ->int:
#     total = 0
#     for i in list_s:
#         if isinstance(i, (int, float)):
#             total += i
#     return total

# print(summator_list_value(lstlst))


#2 Максимум и минимум: Найдите максимальный и 
# минимальный элементы списка без max()/min().

# def min_max(lst:list) -> tuple:
#     min = 0
#     max = 0
#     for i in lst:
#         if i < min:
#             min = i
#         elif i > max:
#             max = i
#         else:
#             continue
#         res = {'min': min, 'max': max}
#     return res

# print(min_max(lstlst))


#3 Среднее значение: Вычислите среднее арифметическое элементов списка.

# def mid_ariphm(lst:list):
#     return sum(lst)/len(lst)

# print(mid_ariphm(lstlst))


#4 Длина списка: Напишите функцию, которая возвращает длину списка без len().

# def leninator(lst):
#     check = 0
#     for _ in lst:
#         check += 1
#     return check

# print(leninator(lstlst))

#5 Обратный порядок: Разверните список в обратном порядке без reverse().
# print(lstlst[::-1])

#6 Удаление дубликатов: Удалите повторяющиеся элементы из списка (сохраните порядок).
# lol = [4, 4, 4, 3, 22, 22, 76, 22, 100, 1, 1, 5, 100]
# print(lol)
# nlst = []
# for _ in range(len(lol)):
#     v = lol.pop(0)
#     if v not in lol:
#         nlst.append(v)
# print(lol)
# print(nlst)
#7 Объединение списков: Соедините два списка в один без + и extend().
# l1 = [1, 3, 5, 7 , 9]
# l2 = [2, 4, 6, 8, 10]
# def co(lst1, lst2):
#     r = []
#     for i in lst1:
#         r.append(i)
#     for i in lst2:
#         r.append(i)
#     return sorted(r)

# print(co(l1, l2))

#8 Вставка элемента: Вставьте число 42 на позицию с индексом 3.
# l = [1, 2, 3, 4, 5]
# l[3] = 42
# print(l)

#9 Удаление по значению: Удалите все вхождения числа 5 из списка.
# l = [1, 5, 2, 3, 4, 5, 6, 6, 5, 5]
# try:
#     while True:
#         l.remove(5)
# except ValueError:
#     print(l)
#10 Четные числа: Верните список только из четных чисел.
# l = [1, 5, 2, 3, 4, 5, 6, 6, 5, 5]
# print([i for i in l if i%2==0])

#11 Подсчет вхождений: Посчитайте, сколько раз элемент 'apple' встречается в списке.
# ll = ['apple', 'f', 'aapple', 'apple', 'apple', 'apple', 'ale']
# print(tuple(ll).count('apple'))

#12 Фильтр по условию: Оставьте в списке только строки длиннее 3 символов.
# ll = ['apple', 'f', 'le', 'pple', 'aple', 'apple', 'ale']
# print([i for i in ll if len(i) > 3])

#13 Уникальные элементы: Проверьте, все ли элементы списка уникальны.
# ll = ['apple', 'f', 'le', 'pple', 'aple', 'apple', 'ale']
# lll = [1, 2, 3, 4, 5, 6, 7, 8]
# print((lambda l: True if len(l) == len(set(l)) else False)(l=lll))

#14 Квадраты чисел: Создайте новый список с квадратами элементов исходного.
# lll = [1, 2, 3, 4, 5, 6, 7, 8]
# print([i**2 for i in lll if isinstance(i, (int, float))])
#15 Замена элементов: Замените все отрицательные числа на 0.
# lll = [1, -2, 3, -4, 5, -6, 7, -8]
# print([i if i >= 0 else 0 for i in lll])
#16 Сортировка по длине: Отсортируйте список строк по их длине.
# ll = ['apple', 'f', 'le', 'pple', 'aple', 'apple', 'ale']
# sor = sorted(ll, key=len)
# print(sor)
            
# Разделение на два: Создайте два списка: один с четными индексами, другой с нечетными.
# lll = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# print(lll)
# print([lll[i] for i in range(len(lll)) if i % 2 == 0])
# print([lll[i] for i in range(len(lll)) if i % 2 != 0])

# Пересечение списков: Найдите общие элементы двух списков (без set).
# l = [1, 2, 33, 4, 5, 6, 7, 8, 9]
# ll = [1, 32, 33, 34, 35, 36, 37, 38, 9]
# print([i for i in l if i in ll])
# Частота элементов: Верните словарь {элемент: количество_вхождений}.
# lll = [1, 2, 1, 1, 3, 3, 3, 4, 5, 6, 7, 8, 9]
# print({i: tuple(lll).count(i) for i in lll})
# Сдвиг списка: Сдвиньте элементы списка на n позиций вправо (например, [1, 2, 3] → [3, 1, 2] для n=1).
# j = [1, 2, 3, 4]
# def sl(lst, n):
#     n = n % len(lst)
#     return lst[-n:]+lst[:-n]

# print(sl(j, 1))
        
# Список без повторений: Удалите элементы, встречающиеся более одного раза.
# lll = [1, 2, 1, 1, 3, 3, 3, 4, 5, 6, 7, 8, 9]
# print(sorted(list(set(lll))))
# print([i for i in lll if tuple(lll).count(i) == 1])


    

        