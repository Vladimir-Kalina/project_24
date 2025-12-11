
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b
        
        


with open('numbers_row.txt', 'w') as f:
    fib = fibonacci()
    for _ in range(100):
        f.write(str(next(fib))+'\n')
    