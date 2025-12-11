# print([i for i in range(10, 1001) if int(str(i)[-2]) % 2 == 0])
# gog = '''
# 	text1
# 	text2
# 	text3
# 	text4
# 	text5
# '''
# print(gog.split())

# dct = {
# 	1: {
# 		1: {
# 			1: 111,
# 			2: 112,
# 			3: 113,
# 		},
# 		2: {
# 			1: 121,
# 			2: 122,
# 			3: 123,
# 		},
# 	},
# 	2: {
# 		1: {
# 			1: 211,
# 			2: 212,
# 			3: 213,
# 		},
# 		2: {
# 			1: 221,
# 			2: 222,
# 			3: 223,
# 		},
# 	},
# 	3: {
# 		1: {
# 			1: 311,
# 			2: 312,
# 			3: 313,
# 		},
# 		2: {
# 			1: 321,
# 			2: 322,
# 			3: 323,
# 		},
# 	},
# }
# from typing import Dict, Any, Union
# def su_dct(data: Dict[Any, Any]) -> int:
#     total = 0
#     for value in data.values():
#         if isinstance(value, dict):
#             total += su_dct(value)
#         elif isinstance(value, (int, float)):
#             total += value
#     return total
        
# p = su_dct(dct)
# print(p)

# lst = [
# 	{
# 		1: 11,
# 		2: 12,
# 		3: 13,
# 	},
# 	{
# 		1: 21,
# 		2: 22,
# 		3: 23,
# 	},
# 	{
# 		1: 24,
# 		2: 25,
# 		3: 26,
# 	},
# ]

# print(sum([sum([j for j in i.values()]) for i in lst]))
        
# lst = [
# 	{
# 		1: (1, 2, 3),
# 		2: (1, 2, 3),
# 		3: (1, 2, 3),
# 	},
# 	{
# 		1: (1, 2, 3),
# 		2: (1, 2, 3),
# 		3: (1, 2, 3),
# 	},
# 	{
# 		1: (1, 2, 3),
# 		2: (1, 2, 3),
# 		3: (1, 2, 3),
# 	},
# ];       
# print(sum([
#     sum([sum([i for i in j]) for j in k.values()]) for k in lst
#     ]))

# pisy =[
# 	'text1',
# 	'text2',
# 	'text3',
# 	'text4',
# 	'text5',
# ]
# print('\n'.join(pisy))
# print([['x' for _ in range(3)] for _ in range(3)])

# print([[i for i in range(1,4)] for _ in range(5)])

# jfj = '''
# 	text1
# 	text2
	
# 	text3
# 	text4
	
# 	text5
# '''

# print('\n'.join([i for i in jfj.split() if i]))

# print([[j for j in range(i, i+3)] for i in range(1, 9, 3)])
# print()
# rr = '''
# 	a-1
# 	b-2
# 	c-3
# 	d-4
# 	e-5
# '''
# dct = {}
# l = [[j for j in i.split('-')] for i in rr.split()]
# print(l)
# for k, v in l:
#     dct[k] = int(v)
# print(dct)

# print({k: int(v) for k, v in [i.split('-') for i in rr.split()]})
llis = [
	[1, 2, 3],
	[4, 5, 6],
	[7, 8, 9],
]
rrr = []
for i in llis:
    for k in i:
        rrr.append(k)          
print(rrr)
       
print ([k for i in llis for k in i])
jopo = [
	[2, 1, 4, 3, 5],
	[3, 5, 2, 4, 1],
	[4, 3, 1, 5, 2],
]

print([sorted(i) for i in jopo])

