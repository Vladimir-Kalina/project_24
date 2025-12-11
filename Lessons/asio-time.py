import time
import asyncio

def sync_download(url):
    print(f"START {url}")
    time.sleep(2)
    print(f"FINIT {url}")
    
def sync_main():
    
    start_time = time.time()
        
    sync_download('URL_1')
    sync_download('URL_2')
    sync_download('URL_3')
    
    stop_time =  time.time()
    
    print(f"result: {stop_time - start_time} sec.")
    return stop_time - start_time
    







async def async_download(url):
    print(f'A {url}')
    await asyncio.sleep(2)
    print(f'BB {url}')
    
async def async_main():
    
    start_time = time.time()
        
    task1 = asyncio.create_task(async_download('URL_1'))
    task2 = asyncio.create_task(async_download('URL_2'))
    task3 = asyncio.create_task(async_download('URL_3'))
    
    await asyncio.gather(task1, task2, task3)
    stop_time =  time.time()
    
    print(f"a result: {stop_time - start_time} sec.")
    return stop_time - start_time

def main():
    print('=== СИНХРОННАЯ ВЕРСИЯ ===')
    sin_test = sync_main() 
    print()
    print()
    print()
    print('=== АСИНХРОННАЯ ВЕРСИЯ ==')
    as_test = asyncio.run(async_main())
    resul = sin_test / as_test
    print(f'Асинхронная версия быстрее в {resul:.2f} раза!')

if __name__ == '__main__':
    main()