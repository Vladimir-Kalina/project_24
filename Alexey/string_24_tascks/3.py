#Повторение строки: Напишите функцию, которая повторяет строку n раз

import timeit

def benchmark_methods():
    text = "abc"
    n = 1000

    methods = {
        'Оператор *': lambda: text * n,
        'Метод join': lambda: "".join([text] * n),
        'Цикл': lambda: "".join(text for _ in range(n)),
    }

    print("Сравнение производительности (n=1000):")
    for name, method in methods.items():
        time_taken = timeit.timeit(method, number=1000)
        print(f"{name}: {time_taken:.6f} сек")

# benchmark_methods()
# Оператор *: 0.000407 сек
# Метод join: 0.004084 сек
# Цикл:       0.027430 сек

def string_repiter(string:str, repit_count: int = 1) -> str:
    return string * repit_count

r = string_repiter(string=' Hello World ', repit_count= 1000)

print(r)