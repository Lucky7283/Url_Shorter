import aiomysql
import asyncio
from config import Configs


class Db():
    def __init__(self):
        self.pool = None

    async def create_pool(self) -> None:
        config = Configs()
        db_config = config.db_config
        minsize = 1,
        maxsize = 100,
        pool_recycle = 300
        self.pool = await aiomysql.create_pool(**sec, minsize=minsize, maxsize=maxsize, pool_recycle=pool_recycle)
        async with self.pool.acquire() as conn:
            async with conn.cursor() as cur:
                await cur.execute(
                    'CREATE TABLE IF NOT EXISTS urls (user_id int , short_url VARCHAR(255) unique, long_url VARCHAR(255))')
                await conn.commit()

    async def close_pool(self) -> None:
        self.pool.close()
        await self.pool.wait_closed()

    # Получение длинной ссылки через короткую и id пользователя
    async def get_long_url(self, short_url, user_id) -> str:
        async with self.pool.acquire() as conn:
            async with conn.cursor() as cur:
                await cur.execute('SELECT long_url FROM urls WHERE short_url = %s, user_id = %s', (short_url, user_id))
                row = await cur.fetchone()
                if row:
                    return row[1]
                return None

    # Добавление новой короткой ссылки
    async def insert_url(self, short_url, long_url) -> bool:
        async with self.pool.acquire() as conn:
            async with conn.cursor() as cur:
                await cur.execute('INSERT INTO urls (short_url, long_url) VALUES (%s, %s)', (short_url, long_url))
                await conn.commit()
                return True

    # Регистрация пользователя
    async def register(self, user_id) -> bool:
        async with self.pool.acquire() as conn:
            async with conn.cursor() as cur:
                await cur.execute('INSERT INTO users (user_id) VALUES (%s)', (user_id,))
                await conn.commit()
                return True

    # Получение всех ссылок пользователя
    async def get_user_urls(self, user_id) -> dict:
        async with self.pool.acquire() as conn:
            async with conn.cursor() as cur:
                await cur.execute('SELECT short_url, long_url FROM users WHERE user_id = %s', (user_id,))
                row = await cur.fetchone()
                if row:
                    return row
                return None

    # Удаление ссылки
    async def delete_url(self, short_url, user_id) -> bool:
        async with self.pool.acquire() as conn:
            async with conn.cursor() as cur:
                await cur.execute('DELETE FROM urls WHERE short_url = %s and user_id = %s', (short_url, user_id))
                await conn.commit()
                return True
        long_url = await self.get_long_url(short_url)
        if long_url:
            return false
        return True


async def main():
    db = Db()


if __name__ == '__main__':
    db = Db()
