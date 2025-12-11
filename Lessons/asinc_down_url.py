import asyncio
import time

#заглушка для загрузки url
async def download_url(url):
    '''имитирует загрузку url'''
    print(f"start download: {url}")
    await asyncio.sleep(2)
    print(f"download complit: {url}")
    return f"data in {url}"

#основная функция
async def main():
    """главная функция которая запускает все загрузки"""
    print('start programm...')
    start_time = time.time()
    
    urls = ['https://site1.com',
            'https://site2.com',
            'https://site3.com']
    
    #TODO запустить все загрузки 
    tasks = []
    for url in urls:
        task = asyncio.create_task(download_url(url))
        tasks.append(task)
        
    
    #ждем завершения всех задач
    
    results = await asyncio.gather(*tasks)
    
    #TODO замерить время
    end_time = time.time()
    
    print(f'все загрузки завершены за {end_time - start_time:.2f} sec')
    print(f"результаты: {results}")
    print('programm complit')
    
    
    
    
#запуск программы
if  __name__ == '__main__':
    asyncio.run(main())