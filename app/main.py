# FastAPI第一个程序与启动项目

from fastapi import FastAPI
app = FastAPI()

# 1.通过命令：uvicorn app.main:app --reload   #启动服务
# 2.通过调试：fastapi dev filename   #安装fastapi[standard]
# 3.通过py运行
import uvicorn
if __name__ == "__main__":
    uvicorn.run('main:app', host="0.0.0.0", port=8000, reload=True)


@app.get("/")
def readroot():
    return{'hallo': 'world'}

@app.get("/hallo")
def hallo():
    return {'message': 'fastapi hallo'}

@app.get("/products/{product_id}")
def read_product(product_id: int):
    return {'product_id': product_id}
