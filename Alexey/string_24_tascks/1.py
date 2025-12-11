# Объединение строк: Напишите функцию, которая принимает две строки 
# и возвращает их конкатенацию.
import timeit

# Тестируем производительность разных методов
def benchmark_methods():
    str1 = "Hello" * 100
    str2 = "World" * 100
    
    # +
    time_plus = timeit.timeit(lambda: str1 + str2, number=10000)
    
    # Метод join
    time_join = timeit.timeit(lambda: "".join([str1, str2]), number=10000)
    
    # f-strings
    time_fstring = timeit.timeit(lambda: f"{str1}{str2}", number=10000)
    
    #format
    time_format = timeit.timeit(lambda: "{0}{1}".format(str1, str2), number=10000)
    
    print(f"Оператор +:    {time_plus:.6f} сек")
    print(f"Метод join:    {time_join:.6f} сек") 
    print(f"f-strings:     {time_fstring:.6f} сек")
    print(f"format:     {time_format:.6f} сек")

benchmark_methods()
#Оператор +:    0.000871 сек
#Метод join:    0.000970 сек
#f-strings:     0.000865 сек !

#format:        0.001845 сек


def string_conckat(str1:str,str2:str) -> str:
    result = ''.join([str1,str2])
    return result

def main():
    a = 'головач'
    b = 'лена'
    c = string_conckat(a, b)
    print(c)
    
if __name__ == '__main__':
    main()