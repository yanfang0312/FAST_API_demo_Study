# 用AI生成API接口
# 用ai生成的代码



# main.py

# 从 fastapi 包中导入 FastAPI 类
from fastapi import FastAPI

# 创建 FastAPI 应用实例
# 这个 app 对象就是整个 Web 应用的核心，后面所有路由都挂载到它上面
app = FastAPI(
    title="FastAPI Hello World",
    description="一个最小可运行的 FastAPI 示例",
    version="1.0.0",
)


# 使用 @app.get 装饰器定义一个 GET 请求路由
# "/" 表示访问根路径，例如 http://127.0.0.1:8000/
@app.get("/")
def read_root():
    """
    根路径处理函数。

    返回值会自动被 FastAPI 转换成 JSON 响应：
    {"message": "Hello World"}
    """
    return {"message": "Hello World"}


# 再定义一个带路径参数的 GET 路由
# 访问 /hello/张三 时，name 参数的值就是 "张三"
@app.get("/hello/{name}")
def say_hello(name: str):
    """
    根据路径参数返回问候语。

    参数:
        name: 从 URL 路径中解析出来的字符串
    返回:
        包含问候语的 JSON 字典
    """
    return {"message": f"Hello, {name}!"}


# 只有当直接运行 python main.py 时，才启动 uvicorn 服务器
# 如果通过命令行 uvicorn main:app --reload 启动，则不会执行这里
if __name__ == "__main__":
    import uvicorn

    # host="127.0.0.1" 表示只允许本机访问
    # port=8000 是服务端口
    # reload=True 表示代码修改后自动重启，方便开发调试
    uvicorn.run("main02:app", host="127.0.0.1", port=8000, reload=True)