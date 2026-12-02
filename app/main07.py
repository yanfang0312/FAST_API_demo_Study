#FastAPI请求参数验证_Query方式

from fastapi import FastAPI, Query

app = FastAPI()

@app.get("/items1")
def read_items1(item_id: str = Query(123)):
    return {"item_id": item_id}

@app.get("/items2")
def read_items2(item_id: str = Query(...)):
    """...表示必须传递"""
    return {"item_id": item_id}


@app.get("/items3")
def read_items3(item_id: str = Query(..., min_length=3, max_length=6)):
    """必须传递，限制字符串长度"""
    return {"item_id": item_id}

@app.get("/items4")
def read_items4(item_id: int = Query(..., gt=3, lt=6)): #greater than, lower than
    """必须传递，限制int的大小"""
    return {"item_id": item_id}

@app.get("/items5")
def read_items5(item_id: int = Query(..., alias="id")):
    """必须传递，前端改变名称"""
    return {"item_id": item_id}

@app.get("/items6")
def read_items6(item_id: int = Query(..., description="此字段用于筛选产品名称")):
    """必须传递，增加描述信息"""
    return {"item_id": item_id}

@app.get("/items7")
def read_items7(item_id: int = Query(..., deprecated=True)):
    """必须传递，标注被弃用"""
    return {"item_id": item_id}

@app.get("/items8")
def read_items8(item_id: str = Query(..., pattern=r'^a\d{2}$')):
    """必须传递，正则表达式，也可以用regex=。。。"""
    return {"item_id": item_id}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run('main07:app', host='127.0.0.1', port=8000, reload = True)

