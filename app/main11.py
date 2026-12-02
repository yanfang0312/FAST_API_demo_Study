# FastAPI表单数据
# 安装 pip install python-multipart==0.0.20
from fastapi import FastAPI, Form
from pydantic import BaseModel
from typing import Annotated

app = FastAPI()



@app.post("/login1")
def login(username:str=Form(...), password:str=Form(...)):
    return {"username":username,"password":password}



class User1(BaseModel):
    username: str
    password: str

@app.post("/login2")
def login2(user:Annotated[User1,Form()]):
    return user



if __name__ == '__main__':
    import uvicorn
    uvicorn.run('main11:app', host="127.0.0.1", port=8000)