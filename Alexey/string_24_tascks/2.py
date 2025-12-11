#Длина строки: Напишите функцию, которая возвращает длину 
#строки без использования len()
import timeit
#1
def str_length1(s):
    count = 0
    for char in s:
        count += 1
    return count
#2
def str_length2(s):
    count = 0
    while s[count:]:
        count += 1
    return count
#3
def str_length3(s):
    if s == '':
        return 0
    return 1 + str_length3(s[1:])
#4
def str_length4(s):
    count = 0
    try:
        while True:
            s[count]
            count += 1
    except IndexError:
        return count
#5        
def str_length5(s):
    return s.count('') - 1
    
#6
def str_length6(s):
    return sum(1 for _ in s)
    
    
def benchmark_methods():
    str1 = "Hello" * 100
    
        
    
    t1 = timeit.timeit(lambda: str_length1(str1), number=10000)
    t2 = timeit.timeit(lambda: str_length2(str1), number=10000)
    t3 = timeit.timeit(lambda: str_length3(str1), number=10000)
    t4 = timeit.timeit(lambda: str_length4(str1), number=10000)
    t5 = timeit.timeit(lambda: str_length5(str1), number=10000)
    t6 = timeit.timeit(lambda: str_length6(str1), number=10000)
    t7 = timeit.timeit(lambda: len(str1), number=10000)
    
    print(f"1:    {t1:.6f} сек")
    print(f"2:    {t2:.6f} сек")
    print(f"3:    {t3:.6f} сек")
    print(f"4:    {t4:.6f} сек")
    print(f"5:    {t5:.6f} сек")
    print(f"6:    {t6:.6f} сек")
    print(f"len:    {t7:.6f} сек")

# 1:      0.066529 сек
# 2:      0.222109 сек
# 3:      0.465904 сек
# 4:      0.075082 сек
# 5:      0.000630 сек !
# 6:      0.103745 сек
# len:    0.000319 сек


def len_string_for(string:str) -> int:
    check = 0
    for _ in string:
        check += 1
    
    return check

# def main():
#     a ='Hellow, banana world!'
#     result = len_string_for(a)
#     print(len(a))
#     print(result)
    
# if __name__ == '__main__':
#     main()