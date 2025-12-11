import time
from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        
        execution_time = end - start
        func_name = func.__name__
        print(f"Функция  '{func_name}' выполнилась за {execution_time} секунд(ы)")
        return result
    return wrapper
    
@timer
def long_running_function(seconds):
    time.sleep(seconds)
    return "готово"
    
    
res = long_running_function(5)
print(f"Результат функции: {res}")