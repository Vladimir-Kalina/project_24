# http_list =['http://111', 'http://222', 'http://333', '1-jgfdhgfdhg.html.', '2-yuyiuyiytuyti.html.', '3-bnvcnbvcnb.html.', 'http://444']
# stroka = 'sdf31099kkkk0kkabcabcabcabcacbcabcabacbaabc'
# strochka ='abcdf'
# # print([c for c in http_list if c[:7] == 'http://'])
# # print(stroka.find('0'))
# # print(stroka[5])

# # print([i for i in range(10, 1000) if int(str(i)[0])+int(str(i)[-1]) == 5])
# # print(''.join(set(list(stroka))))
# # print(''.join(dict.fromkeys(stroka)))
# list_1 = [9, 10 , -8, -7, -2, -3, 1, 4, 5, 6]
# # print(len([i for i in list_1 if i < 0]))
# # print([i for i in list_1 if i >= 0])
# # print(strochka[:-2]+strochka[-1])
# # print([i for i in http_list if i[-6:] == '.html.'])
# fl_list = [1.456, 2.125, 3.32, 4.1, 5.34]
# # print([float(f'{i:.2f}') for i in fl_list])
# # print([round(i, 2) for i in fl_list])
# dic_t = {
# 	'a': 1,
# 	'b': 2,
# 	'c': 3, 
# 	'd': 4,
# }
# # print([i for i in dic_t.values()])
# # a = 'hello' 
# # b= 'hello'
# # print((lambda a, b: a[0] == b[0])(a, b))
# ziro_str = 'hfu0lol0gigigi0spock'
# def indekser(string):
#     check = '0'
#     coun = 0
#     ind = -1
#     for i in string:
#         if i == check:
#             coun += 1
#         ind += 1
#         if coun == 3:
#             return ind
#     return False
# print(indekser(ziro_str))

# def ind_exer(text):
#     zero_pos = [k for k, v in enumerate(text) if v == '0']
#     return zero_pos[2] if len(zero_pos) >= 3 else -1

# print(ind_exer(ziro_str))

# bl_str = '12,34,56'
# print(sum([int(i) for i in bl_str.split(sep=',')]))
# date_def = '2025-12-31'
# d_k = ['year', 'month', 'day']
# print(dict(zip(d_k, date_def.split(sep='-'))))
# ddd = {
# 	'a': 1,
# 	'b': 2,
# 	'c': 3, 
# 	'd': 4,
# }
# print(set(i for i in ddd.values()))
# qq = '034985asldf092834r'
# def char_p(text):
#     ff = [k for k,v in enumerate(text) if v not in '1234567890']
#     return ff[0] if len(ff) > 0 else -1
# print(char_p(qq))
# cheslo = 2340986792356
# print(len([i for i in list(str(cheslo)) if (int(i) & 1) == 0]))
# print([i for i in ddd.keys()])
# ss = 'abcdfg'
# print(''.join([i.upper() if v % 2 == 0 else i for v, i in enumerate(ss)]))
# gg ='aaa bbb ccc'
# print(' '.join([''.join([v.upper() if k == 0 else v for k, v in enumerate(i)]) for i in gg.split()]))
# print(gg.title())
# date_de = '2025-12-31'
# print(tuple(date_de.split('-')[::-1]))
# rr ='023m0df0dfg0'
# print(set([k for k, v in enumerate(rr) if v == '0']))
# aaa = 'abcdefg'
# print(''.join([i for k, i in enumerate(aaa, 1) if k % 3 != 0]))
# lol =[1, 2, 3, 4, 5, 6]
# print(sum([i for i in lol if lol.index(i) % 2 == 0])/sum([i for i in lol if lol.index(i) % 2 != 0]))
# print(sum(lol[::2])/sum(lol[1::2]))
# lis_d =['2025', '12', '31']
# print(tuple(lis_d[::-1]))
# vv ='AbCdE'
# print(vv.swapcase())
# print()
# def slivatel(lister):
   
#     res = []
#     for i in range(0, len(lister), 2):
         
#         res.append(int(str(lister[i])+str(lister[i+1])))
        
#     return res
# print(slivatel(lol))

# print([int(str(lol[i])+str(lol[i+1])) for i in range(0, len(lol), 2)])

# ppp ='aaa bbb ccc eee fff'
# print(' '.join([v.title() if i % 2 != 0 else v for i, v in enumerate(ppp.split()) ]))
# ch ='A'
# print(ch.isupper())
# count = 123789
# print(int(''.join([i for i in str(count) if int(i) % 2 == 0])))
# dat =('2025', '12', '31')
# key = ('year', 'month', 'day')
# print(dict(zip(key, dat)))
# print([i for i in range(1, 11)])
# tt = 'fasHhOOOhjJ'
# print((lambda tt: True if len([i for i in tt if i.isupper()]) <= 2 else False)(tt))
# celka = ['1', '2', '3', '4', '5']
# print([int(i) for i in celka])
# #print([i for i in range(1, 101)])

# print(celka[::-1])
# print()
# txt1 = 'abcde'
# txt2 = '12345'
# print(dict(zip(txt1, txt2)))
# jj = '234J2fff34K243J234'
# print((lambda my_list: True if len([i for i in my_list if i.isalpha()]) <= 3 else False)(jj))
# digit = 4235178907677135
# print([int(i) for i in str(digit)[::-1] if (int(i) & 1) == 0][0])
# mm ='abcde abcde abcde'
# print(' '.join([i.replace(i[0], '!') for i in mm.split()]))
# xx = ['1', '2', '3', '4', '5']
# print(sum([int(i) for i in xx]))
# print([i for i in range(1, 7)])
# lst1 = [1, 2, 3]
# lst2 = [4, 5, 6]
# # lst1.append(lst2)
# lst1.extend(lst2)
# print(lst1)
# s = [1, 2, 3, 4, 5, 6]
# print(sum(s[:(len(s)//2)]))
# print([i for i in range(1,10,2)])
# tpl1 = (1, 2, 3)
# tpl2 = (4, 5, 6)
# print(tpl1 + tpl2)
# dct1 = {
# 	'a': 1,
# 	'b': 2,
# }
# dct2 = {
# 	'c': 3, 
# 	'd': 4,
# }
# dct1.update(dct2)
# print(dct1)
# print(sum(s[:(len(s)//2)])/sum(s[(len(s)//2):]))
# vv = 1357
# print((lambda count: True if len([i for i in str(count) if (int(i) & 1) == 0]) == 0 else False)(vv))

# g = 'abcba'
# print(g == g[::-1])

# st1 = {1, 2, 3}
# st2 = {4, 5, 6}
# st1.update(st2)
# print(st1)



# vowels_en = {'a', 'e', 'i', 'o', 'u', 'y'}
# jfj = 'orre ifmv. xkf;;as dfiuc naaaaaaaaaa aaaaaaaaaaa'
# print(' '.join([''.join([char for char in word if char not in vowels_en]) for word in jfj.split()]))
# st1 = {1, 2, 3, 4, 5}
# st2 = {4, 5, 6, 7, 8}
# print(st1.intersection(st2))
# st1 = {1, 2, 3, 4, 5}
# st2 = {4, 5, 6, 7, 8}
# print(st1.symmetric_difference(st2))
# lst1 = [1, 2, 3, 4, 5]
# lst2 = [4, 5, 6, 7, 8]
# print(list(set(lst1).intersection(set(lst2))))
# itg = '23455467'
# print(itg.isdecimal())


# lst1 = [1, 2, 3, 4, 5]
# lst2 = [1, 2, 3]
# print((lambda l1, l2: True if len([i for i in l1 if i in l2]) == len(l1) else False)(lst1, lst2))

# txt1 = '12345'
# txt2 = '45678'
# print(''.join([i for i in txt1 if i in txt2]))

# ses = 'a bc def ghij'
# print(' '.join([i.upper() if len(i) < 4 else i for i in ses.split()]))
# sasat = '1,2,3,4,5,6,7,8,9,000,767'
# print(max([int(i) for i in sasat.split(sep=',')]))
# kebab = 'kebab-case'
# snake = 'snake_case_awqa_hwwqqh_puuup_ohjhjo'
# camel = 'camelCase'

# print('_'.join(kebab.split('-')))
# print(''.join([i.title() if k != 0 else i for k, i in enumerate(snake.split('_'))]))
# print(''.join(['_' + i.lower() if i.isupper() else i for i in camel]))

# lz = [100, 122, 1100, 23, 11, 10, 0, 55, 50000]
# print([ i for i in lz if tuple(str(i)).count('0') < 2])

# print([i for i in range(1, 1001) if sum([int(j) for j in str(i)]) == 13])
# xc = [1, 2, 3]
# print([i for i in xc for _ in range(2)])
# lst1 = [1, 2, 3]
# lst2 = [4, 5, 6]
# for i in range(len(lst1)):
#     print(f"'{lst1[i]},{lst2[i]}'")
# sp = [1, 266, 3234, 4, 5, 699, 7, 8, 900]
# chhh = 245
# print([i for i in sp if chhh % i == 0])


# sp = [111, 266, 3234, 4, 555, 699, 74, 8, 900]
# bb = []
# for i in sp:
#     if i < 10:
#         for _ in range(2):
#             bb.append(i)
#     else:
#         bb.append(i)
        
# print(bb)

# print([i for i in sp for _ in range(1 + (i < 10))])
# print([i for i in sp for _ in range(2 if i < 10 else 1)])

# trio = 303000303
# print([k for k, i in enumerate(str(trio)) if i == '3'])
# sp = [111, 266, 3234, 4, 555, 699, 74, 8, 900]
# print([i for i in sp if len(str(i)) == len(set(str(i)))])

# lst1 = [1, 2, 3]
# lst2 = [1, 2, 3, 4, 5]
# while len(lst1) != len(lst2):
#     lst2.pop()
# print(len(lst1) == len(lst2))
# lkl = [123, 456, 789]
# print([int(str(i)[::-1]) for i in lkl])
# zz = [1, '', 2, 3, '', 5]
# print([i for i in zz if i ])
# mx = [
# 	[1, 2, 3],
# 	[4, 5, 6],
# 	[7, 8, 9],
# ]

# for i in mx:
#     for j in i:
#         print(j)
        
# ii =  17
# print([i for i in range(1, ii+1) if ii % i == 0])

# print([i for i in range(10, 1001) if int(str(i)[0])%2 == 0])
# gg = [
# 	[1, 2, 3],
# 	[4, 5, 6],
# 	[7, 8, 9],
# ]
# print(sum([sum(i) for i in gg]))
dct = {
	1: {
		1: 11,
		2: 12,
		3: 13,
	},
	2: {
		1: 21,
		2: 22,
		3: 23,
	},
	3: {
		1: 24,
		2: 25,
		3: 26,
	},
}
print(type(dct) == type(dict()))
print(sum([sum([i for i in dc.values()]) for dc in dct.values()]))
# lst1 = [i for i in range(51)]
# print(lst1)
# for i in range(0, len(lst1)-1, 5):
#     lst1.remove(i)
# print(lst1)

# k = 75
# j = 45
# print([i for i in range(1, k if k >= j else j) if k % i == 0 and j % i == 0])
# txt1 = 12345
# txt2 = 45678
# res = set([int(i) for i in str(txt1)])
# res.intersection_update(set([int(i) for i in str(txt2)]))
# print(tuple(res))
# hui = [
# 	[
# 		[11, 12, 13],
# 		[14, 15, 16],
# 		[17, 17, 19],
# 	],
# 	[
# 		[21, 22, 23],
# 		[24, 25, 26],
# 		[27, 27, 29],
# 	],
# 	[
# 		[31, 32, 33],
# 		[34, 35, 36],
# 		[37, 37, 39],
# 	],
# ]
# print(sum([sum([sum([k for k in j]) for j in i]) for i in hui]))

# jjjj = [i for i in range(1, 1000, 3)]
# print([i for i in jjjj if i % 5 == 0])
# [4, 9, 25, 49, 121, 169, 289, 361, 529, 841, 961]
# iiii = 361
# print((lambda i_nt: True if len([i for i in range(1, i_nt + 1) if i_nt % i == 0]) == 3 else False)(iiii))




# dct = {
# 	1: {
# 		1: 11,
# 		2: 12,
# 		3: 13,
# 	},
# 	2: {
# 		1: 21,
# 		2: 22,
# 		3: 23,
# 	},
# 	3: {
# 		1: 24,
# 		2: 25,
# 		3: 26,
# 	},
# }
# print(sum([sum([j for j in i.values()]) for i in dct.values()]))