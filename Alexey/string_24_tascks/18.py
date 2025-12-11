# Объединение списка в строку: Напишите функцию, которая объединяет 
# список строк в одну строку через запятую.

my_lis =['dfdf', 'dfdf', 'dfdf', 'dfdf', 'dfdf', 'dfdf', 'dfdf',] 
my_2 = [str(i) for i in range(1000) if i % 7 == 0]

print(','.join(my_lis))
print('_:-:-:_'.join(my_2))
