# FastAPI请求参数类型验证
# Python原生类型注解

from typing import Union, Optional, List
from fastapi import FastAPI

app = FastAPI()

@app.get("/items1/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id}

@app.get("/items2/{item_id}")
def read_item2(item_id: str):
    return {"item_id": item_id}

@app.get("/items3/{item_id}")
def read_item3(item_id: Union[str, int]): #str int二选一
    return {"item_id": item_id}

@app.get("/items4/{item_id}")
def read_item4(item_id: Union[str, int] = 110):
    """这个不可用默认参数，后面的=110没用"""
    return {"item_id": item_id}

@app.get("/items5")
def read_item5(item_id: Union[int, None] = None):
    return {"item_id": item_id}

@app.get("/items6")
def read_item6(item_id: Optional[int] = None):
    """Optional是Union的缩写"""
    return {"item_id": item_id}

@app.get("/items7")
def read_item7(item_id:List):
    return {"item_id": item_id}

# @app.get("/items7/item_id")   #不能用在路径参数里，因为路径参数多个值要用/隔开
# def read_item7(item_id:List):
#     return {"item_id": item_id}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run('main06zhujie:app', host="127.0.0.1", port=8000, reload=True)