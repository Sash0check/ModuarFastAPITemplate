import uvicorn

from app import init_app, init_app2

if __name__ == '__main__':
    uvicorn.run(init_app2())