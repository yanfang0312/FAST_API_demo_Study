# FastAPI请求参数验证_Field方式
from enum import Enum

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class User(BaseModel):
    name: str = Field(default = '吕布')
    age: int = Field(...)   # ...必填字段

@app.post("/users/")
def creat_uer(user:User):
    return user



class Product(BaseModel):
    price: float = Field(..., gt=0, le=1000, description='价格')

@app.post("/products/")
def creat_product(product:Product):
    return product



class Account(BaseModel):
    username: str = Field(..., min_length=3, max_length= 20)
    password: str = Field(..., pattern=r'^\d{6,}$')

@app.post("/accounts/")
def creat_account(account:Account):
    return account



class Item(BaseModel):
    name: str = Field(..., title='商品名称', description='必填长度不超过50', examples=['手机'])

@app.post("/items/")
def creat_item(item:Item):
    return item



from pydantic import field_validator
class User2(BaseModel):
    email: str

    @field_validator('email')
    def validate_email(cls, v):
        if '@' not in v:
            raise ValueError('邮箱格式错误')
        return v

@app.post("/users2/")
def creat_user2(user:User2):
    return user



class Order(BaseModel):
    items: list = Field(..., min_items=1)
    address: str = Field(..., description='配送地址')

@app.post("/orders/")
def creat_order(order:Order):
    return order



class Status(str, Enum):
    ACTIVE = 'active'
    INACTIVE = 'inactive'

class Task(BaseModel):
    status: Status = Field(default = Status.ACTIVE)

@app.post("/tasks/")
def get_task(task:Task):
    return task



if __name__ == '__main__':
    import uvicorn
    uvicorn.run('main10:app', host="127.0.0.1", port=8000, reload=True)