# FastAPI查询参数
# 声明的参数不是路径参数时，路径操作函数会把该参数自动解释为查询参数
from fastapi import FastAPI

app = FastAPI()

@app.get("/query1")
def page_limit(page, limit):
    return {"page": page, "limit": limit}

@app.get("/query2")
def page_limit2(page: int, limit = None):
    if limit:
        return {"page": page, "limit": limit}
    return{"page": page}

@app.get("/query3/{page}")
def page_limit3(page: int, limit = None):
    if limit:
        return {"page": page, "limit": limit}
    return{"page": page}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main04:app", reload=True)




