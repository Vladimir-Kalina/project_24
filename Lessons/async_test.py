import aiohttp
import asyncio

async def main():
    async with aiohttp.ClientSession() as session:
        async with session.get('https://httpbin.org/json') as response:
            print("Status:", response.status)
            data = await response.json()
            print("Data:", data)

# Запуск асинхронной функции
if __name__ == "__main__":
    asyncio.run(main())