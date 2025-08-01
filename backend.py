import logging
import random

from fastapi import FastAPI, Body
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager

from DB import Db


@asynccontextmanager
async def lifespan(app: FastAPI):
    await db.create_pool()
    yield
    await db.close_pool()


app = FastAPI(lifespan=lifespan())
db = Db()


@app.post('/login')
async def login(data=Body()):
    user_id = data['user_id']
    await db.register(user_id)


@app.post('/register')
async def register(data=Body()):
    user_id = data['user_id']
    await db.register(user_id)
    return JSONResponse(content={"Message": "OK"}, status_code=200)


@app.get('/get_url')
async def get_short(short_url: str):
    try:
        print('status:', "OK")

        long_url = await db.get_long_url(short_url, )
        if long_url:
            print('find:', long_url)
            print('long_url:', long_url)

            return JSONResponse(content={"Long_url": long_url}, status_code=200)

        return JSONResponse(content={"Message": "Server error"}, status_code=400)
    except Exception as e:

        logging.critical(f'Error while getting long url: {e}')


@app.post('/add_url', )
async def add(data=Body()):
    short_url = random.sample(k=5,
                              population=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I',
                                          'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X',
                                          'Y', 'Z'])
    short_url = ''.join(short_url)
    check_short_url = await db.get_long_url(short_url)
    while check_short_url:
        short_url = random.sample(k=5,
                                  population=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I',
                                              'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X',
                                              'Y', 'Z'])
        short_url = ''.join(short_url)
        check_short_url = await db.get_long_url(short_url)
    if data['long_url']:
        long_url = data['long_url']
    else:
        return JSONResponse(content={'status': 'Request not has url'}, status_code=400)
    succes = await db.insert_url(short_url=short_url, long_url=long_url)
    if succes:
        return JSONResponse(content={'status': 'OK'}, status_code=200)
    return JSONResponse(content={'status': 'ERROR'}, status_code=400)


@app.post('/delete')
async def delete(data=Body()):
    short_url = data['short_url']
    await db.delete_url(short_url)
    return JSONResponse(content={'status': 'OK'}, status_code=200)


@app.post('/users')
async def get_users_urls(data=Body()):
    user_id = data['user_id']
    urls = await db.get_user_urls(user_id)
    if urls:
        return JSONResponse(content={'status': 'OK', 'urls': urls}, status_code=200)
    return JSONResponse(content={'status': 'Not found'}, status_code=400)
