import asyncio
from aiohttp import ClientSession
from status.sites import URLS

"""
"Ревизорро" (Проверка статус-кодов)
Суть: Есть список из 50 URL (возьми любые реальные). Нужно проверить, какие из них живы (200), какие перенаправляют (301/302), а какие мертвы (404/500).

Работа со свойством response.status.

Обработка редиректов (allow_redirects=False vs True).

Формирование красивого отчета.

Усложнение: Делаем так, чтобы скрипт записывал результаты в файл report.txt.
"""


async def fetch_one(sem: asyncio.Semaphore, url: str, session: ClientSession):
    try:
        async with sem:
            async with session.get(url, timeout=5, allow_redirects=False) as response:
                return f"{url}: {response.status}"
    except Exception:
        return f"{url}: error"    

async def get_status(sites: list, session: ClientSession):
    tasks = []
    sem = asyncio.Semaphore(20)

    for url in sites:
        task = asyncio.create_task(fetch_one(sem, url, session))
        tasks.append(task)

    return await asyncio.gather(*tasks)    


async def main():
    sites = URLS
    async with ClientSession() as session:
        status_list = await get_status(sites, session)
        for resp in status_list:
            print(resp)

        with open("report.txt", "w", encoding="utf-8") as f:
            for line in status_list:
                f.write(line + "\n")


if __name__ == "__main__":
    asyncio.run(main())