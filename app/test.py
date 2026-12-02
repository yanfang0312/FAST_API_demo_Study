from fastapi import FastAPI

app = FastAPI()

from fastapi import Header

@app.get("/api/info")
def info(
    user_agent: str | None = Header(None),
    x_token: str = Header(..., alias="X-Token"),   # 下划线自动转连字符
):
    return {"ua": user_agent, "token": x_token}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run("app.test:app", reload=True)