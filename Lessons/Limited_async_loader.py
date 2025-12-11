import asyncio
import aiohttp
from io import BytesIO
from PIL import Image
save_path = r'D:\my_project\Lessons\jpg\image.jpg'
max_connections = 3
pool = asyncio.Semaphore(max_connections)



async def jpg_downloader(url, save_path=None):
    if save_path is None:
        save_path= 'D:\\my_project\\Lessons\\jpg\\'
    
    try:    
        async with pool:
            async with aiohttp.ClientSession() as session:
                async with session.get(url) as response:
                    if response.status == 200:
                        #проверяем что это изображение
                        content_type = response.headers.get('content-type', '')
                        if 'image' not in content_type:
                            print('Это не изображение!')
                            return False
                        
                        #прверяем что данные не пустые
                        image_data = await response.read()
                        if not image_data:
                            print(f'Пустой URL: {url}')
                            return False
                        
                        
                        my_image = Image.open(BytesIO(image_data))
                        
                        #создаем уникальное имя
                        filename = f"image_{hash(url) & 0xFFFFFF}.jpg"
                        full_path = save_path+filename
                        
                        my_image.save(full_path)
                        print(f'Image save: {full_path}')
                        return True
                    
                    
                    else:
                        print(f"Ошибка: {response.status} для {url}")
                        return False
    except Exception as e:
        print(f"❌ Ошибка при загрузке {url}: {e}")
        return False            
# Запуск асинхронной функции
# asyncio.run(jpg_downloader(url=url))        


async def main(urls):
   
    tasks = []
   
    for i, url in enumerate(urls, 1):
       print(f'start download {i}: {url}')
       task = jpg_downloader(url=url)
       tasks.append(task)  
    
    result = await asyncio.gather(*tasks, return_exceptions=True)
    
    
    sucessful = sum(1 for r in result if r is True)
    print(f'\n complite {sucessful}/{len(urls)}')
    
    
if __name__ == "__main__":
    
    urls =[
    'https://i.pinimg.com/736x/d5/cc/6e/d5cc6e7b0a0ebadca6470bfb4a5989ed.jpg',
    'https://i.pinimg.com/1200x/57/c6/d4/57c6d486a324e62ef15419f7be368977.jpg',
    'https://i.pinimg.com/1200x/53/04/99/530499b7a2fb7d4a00ce3953931b5373.jpg',
    'https://i.pinimg.com/736x/ba/a6/ba/baa6ba17f469a0c49f52990b05004112.jpg',
    'https://i.pinimg.com/736x/c8/10/3c/c8103c073aa38293c6a1e98769cd1d1e.jpg',
    'https://i.pinimg.com/736x/26/00/e1/2600e1d387f6afd05ff8cdd0292f6928.jpg',
    'https://i.pinimg.com/736x/47/74/53/4774537f12b8cfe5231ce85b9dc734ac.jpg',
    'https://i.pinimg.com/736x/73/21/ca/7321ca8e5d0be92d1e6d85e0d11df93f.jpg',
    'https://i.pinimg.com/736x/4f/1a/81/4f1a814d0aab3c37378ff2eca90afa4f.jpg',
    'https://i.pinimg.com/1200x/bc/31/85/bc3185f3cf0e060f2e1fb3d3c532c288.jpg'
    ]
       
    asyncio.run(main(urls=urls))