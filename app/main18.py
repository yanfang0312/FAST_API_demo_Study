# FastAPI响应类型_其它格式

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# 以本文件所在目录（app/）为基准，避免相对路径受启动目录影响
BASE_DIR = Path(__file__).resolve().parent


@app.get('/string1')
async def get_string1():
    return 'Hello World'  # content type:text/plain

@app.get('/string2')
async def get_string2():
    return '<html><body>Hello World</body></html>'

@app.get('/string3', response_class= HTMLResponse)
async def get_string3():
    return '<html><body>Hello World</body></html>'

@app.get('/redrict1')
async def get_redirect():
    return RedirectResponse(url='/string1')

@app.get('/items')
async def get_items(name: str):
    return {'name':name}

@app.get('/redrict2')
async def get_redirect2():
    return RedirectResponse(url='/items?name=Jack')

# 挂载html目录
app.mount('/html', StaticFiles(directory=BASE_DIR / 'templates', html=True))
app.mount('/static', StaticFiles(directory=BASE_DIR / 'data'))


if __name__ == '__main__':
    import os
    import sys

    # 直接运行本文件时（工作目录可能是 app/），把项目根目录加进 sys.path
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

    import uvicorn
    uvicorn.run('app.main18:app', host="127.0.0.1", port=8000, reload=True)