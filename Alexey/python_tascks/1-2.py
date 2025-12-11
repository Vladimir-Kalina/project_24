my_string = 'Hello, world!'
my_string2 = 'Hello'
my_number = 4454
my_number2 = 233
list1 = [1, 2, 3, 4, 5, 6]
dict_dete = {
	'year' : '2025',
	'month': '12',
	'day'  : '31',
}

# print(len(my_string))
# print(my_string[-1])

# if (my_number & 1) == 0:
#     print(True)
    
# if my_string[0] == my_string2[0]:
#     print(True)
    
# print(int(str(my_number)[0]))
# print(int(str(my_number)[-1]))
# print(int(str(my_number)[0]) + int(str(my_number)[-1]))
# print(len(str(my_number)))

# print(int(str(my_number)[0]) == int(str(my_number2)[0]))
# print(list1[0:3])
# if len(my_string) > 1:
#     print(my_string[-2])
    
# if (my_number % my_number2) == 0:
#     print(True)
# else:
#     print(False)
    
# print(list(my_string))
# print(list1[2:5])
# print(f'{dict_ator["year"]}-{dict_ator["month"]}-{dict_ator["day"]}')

# for i in range(3,101,3):
#     print(i)
# print(list1[-2:])
# print(set(my_string))
# print(sum([i for i in range(1,101,2)]))
# print(my_number % my_number2)
# print(list1[::2])
#          1.6
# print(sum(list1))
# print(sum([i**0.5 for i in list1]))
lis_negativ = [-1, 2, -3, 4, 5, 11]
# print(sum([i for i in lis_negativ if i > 0 and i < 10]))

abcde = 'abcde'
# for i in [i for i in abcde[::-1]]:
#     print(i)
di_capr = {
	'a': 1,
	'b': 2,
	'c': 3, 
	'd': 4,
}
print(sum([v**2 for v in di_capr.values()]))

print(list(abcde))   

count = 12345

print(list(str(count)))
print(int(str(count)[::-1]))
print(sum([int(i) for i in str(count)]))

tup_my = (1, 2, 3, 4, 5)
print(sum(tup_my))

print([i+i*0.1 for i in list1])
print(abcde[:3])
print(abcde[-3:])

for k, v in di_capr.items():
    di_capr[k] = v*2
print(di_capr)

print(abcde[::2])

for i in str(count)[::-1]:
    print(i)
    
gg ='sdfg sdfg dgf dsg'
ff = {i: v for i,v in enumerate(gg.split())} 
print(set(gg))