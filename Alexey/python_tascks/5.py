from datetime import datetime, date, timedelta
# print(datetime.date.today())

# count = input('число сюда : ')
# print(int(count)**0.5)
# print('x'*5)
# figa = 'aaa bbb ccc eee fff'
# print(' '.join([i for k, i in enumerate(figa.split()) if k % 2 == 0]))
# d = input('год-месяц-день: ')
# print((lambda dat: True if hasattr(dat, 'year') else False)(dat = datetime.strptime(d, '%Y-%m-%d').date()))
# try:
#     cou = int(input())
#     print(True)
# except ValueError:
#     print(False)
# print(''.join([str(i) for i in range(1,6)]))

# lol = [1, 2, 3, 4, 5, 6]
# for i in range(0, len(lol)-1, 2):
#     print(lol[i:i+2])

# ss = input('2 целых числа через пробел:')

# print([i for i in range(int(ss.split()[0]), int(ss.split()[-1])+1)])
# try:
#     d = input('yyyy-mm-dd: ')
#     print((lambda dat: dat.weekday() if hasattr(dat, 'day') else print("don't valid date"))(dat = datetime.strptime(d, '%Y-%m-%d').date()))
# except Exception as e:
#     print(f'lol: {e}')
# print((lambda ye: True if ye % 4 == 0 and (ye % 100 != 0 or ye % 400 == 0) else False)(ye=int(input('год высокосный?: '))))
    
# print(''.join([str(i) for i in range(1,6,)][::-1]))
# kk = [1, 2, 3, 4, 5, 6]
# print([kk[i+1] if i % 2 == 0 else kk[i-1] for i in range(len(kk))])
# import math
# n = int(input('int: '))
# print(math.factorial(n))
# print('-'+'-'.join([str(i) for i in range(1,6)])+'-')
# ss ='1 22 333 4444 22 5555 1'
# print(' '.join([str(i) for i in ss.split() if len(i) < 4]))

# bern = input('yyyy-mm-dd:  ')
# def bern_age(dat):
#     bern_day = datetime.strptime(dat, '%Y-%m-%d').date()
#     age = datetime.today().year - bern_day.year
#     return age

# print(bern_age(bern))
# while True:
#     v = input('3 int: ')
#     val = [int(i) for i in v.split()]
#     v_max = max(val)
#     val.remove(v_max)
#     v1 = val.pop()
#     v2 = val.pop()
#     if v_max**2 == v1**2 + v2**2:
#         print(True)
#     else:
#         print(False)
# c = 35142
# print(int(''.join(sorted([i for i in str(c)]))))
    
    
# import re
# pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
# email = input('your email: ')
# if re.match(pattern=pattern, string=email):
#     print('gg')
# else:
#     print(False)

# d = datetime.strptime(input("add date: yyyy-mm-dd ").strip(), '%Y-%m-%d').date()
# dnow = datetime.today().date()
# if dnow.year == d.year and dnow >= d:
#     print(True)
# else:
#     print(False)
# p = [123, 456, 789]     
# print([int(j) for i in p for j in str(i)])

# import re
# iphon = input('your phon: ')
# patt = r'\+\d[\d-]+'
# math = re.search(patt, iphon)
# print(f'search: {math.group()} in {math.start()}')
# gj = input('10 integer: ')
# gl = [int(i) for i in gj.split()]
# print(sum(gl) // len(gl))

# def weekends():
#     curent_year = datetime.now().year
#     start_date = date(curent_year, 1, 1)
#     end_date = date(curent_year, 12, 31)
    
#     weekend = []
#     curent_date = start_date
#     while curent_date <= end_date:
#         if curent_date.weekday() >= 5:
#             weekend.append(curent_date.isoformat())
#         curent_date += timedelta(days=1)
#     return weekend

# dd = 123456
# r = []
# for i in range(1, len(str(dd)), 2):
#     r.append(str(dd)[i-1:i+1])
# print(sum([int(i) for i in r]))
# d_year = 2026
# def pyatnica(year:int):
#     start_date = date(year=year, month=1, day=1)
#     end_date = date(year=year, month=12, day=31)
#     curent_date = start_date
#     res = []
#     while curent_date <= end_date:
        
#         if curent_date.day == 13 and curent_date.weekday() == 4:
#             print('check')
#             res.append(curent_date.isoformat())
#             print('ok'*10)
#         curent_date += timedelta(days=1)
#     return res
def iso_formater(yyyy_m_d:str):
    o = yyyy_m_d.split('-')
    if len(o[1]) < 2:
        o[1] = f'0{o[1]}'
    if len(o[2]) < 2:
        o[2] = f'0{o[2]}'
    return '-'.join(o)

y = "2025-4-6"
print(iso_formater(y))

print('-'+'-'.join([str(i) for i in range(1,6)])+'-')

def g():
    start_date = datetime.now()
    n_m = start_date.month 
    curent_date = start_date
    it_is = start_date
    while curent_date.month == n_m:
        curent_date += timedelta(days=1)
        it_is = curent_date
    return it_is.strftime("%A")
    
print(g())

stroka = 'asdfuuu'
print({k:(round((tuple(stroka).count(k) / len(stroka)) * 100)) for k in stroka })

xxx = '1234567' # 593
x = [' '+xxx[i] if i % 3 == 0 else xxx[i] for i in range(len(xxx)-1, -1, -1)]
print(x)
cc = [' '+xxx[i] for i in range(1, len(xxx)-1, 3)]
cx = ' '.join([xxx[::-1][i:i+3]for i in range(0, len(xxx), 3)])[::-1]
print(cc)
print(cx)

def skoka_dney(d1, d2):
    try:
        if isinstance(d1, str):
            date_1 = datetime.strptime(d1, '%Y-%m-%d').date() 
        elif isinstance(d1, date):
            date_1 = d1
        
        if isinstance(d2, str):
            date_2 = datetime.strptime(d2, '%Y-%m-%d').date()
        elif isinstance(d2, date):
            date_2 = d2
        
        if date_1 >= date_2:
            diff = date_1 - date_2
            return diff.days
        elif date_1 < date_2:
            diff = date_2 - date_1
            return diff.days
        else:
            return False
    except ValueError:
        return 'no date!' 
    
d1 = '2025-12-31'
d2 = '2025-12-31'
print(skoka_dney(d1=d1, d2=d2))
import random
print([random.randrange(1, 101) for i in range(11)])

print(' '.join([str(i)+str(i+1) for i in range(1, 8, 2)]))

gg = [1, 2, 3, 3, 4, 5]

res = any(gg[i] == gg[i+1] for i in range(len(gg)-1))
print(res)