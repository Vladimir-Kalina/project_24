from functools import wraps

def retry(n):
    
        def decorator(func):
            @wraps(func)
            
            def wrapper(*args, **kwargs):
                last_exception = None
                for i in range(1, n+1):
                    try:
                        result = func(*args, **kwargs)
                        return result
                    except ValueError as e:
                        last_exception = e
                        print(f"Попытка {i} не удалась")
                raise last_exception    
            return wrapper
        return decorator


@retry(n=3)
def unstable_function():
    import random
    num = random.randint(0, 5)
    if num < 4:
        raise ValueError("random error")
    return "Good!"


print(unstable_function())