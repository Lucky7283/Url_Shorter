import uvicorn
import logging

if __name__ == '__main__':
    try:
        logging.basicConfig(level=logging.debug)
        uvicorn.run('backend:app', host='0.0.0.0', port=8000)
    except Exception as e:
        print('For a time start we had error:', e)



# if __name__ == '__main__':
#     import random
#     print(random.sample([1,2,3,4,5,6,7,8,9,10], 5))