# ORM基础配置

from fastapi import FastAPI

from typing import Dict

app = FastAPI()

# Tortoise-ORM 配置（aerich 也要求变量必须叫 TORTOISE_ORM）
TORTOISE_ORM: Dict = {
    "connections": {
        # 开发环境使用 SQLite（基于文件，无需服务器）
        # "default": "sqlite://db.sqlite3",
        # 生产环境示例：PostgreSQL
        # "default": "postgres://user:password@localhost:5432/dbname",
        # 生产环境示例：MySQL
        "default": "mysql://user:00000000@127.0.0.1:3306/fastapi_db",
    },
    "apps": {
        "models": {
            "models": ["app.models", "aerich.models"],  # 模型模块 + Aerich 迁移模型
            "default_connection": "default",
        },
    },
    # 时区配置
    "use_tz": False,     # 是否使用时区
    "timezone": "UTC",   # 默认时区
}

# 把 Tortoise ORM 注册到 FastAPI（启动时连接数据库；generate_schemas=True 会自动建表）
from tortoise.contrib.fastapi import register_tortoise

register_tortoise(
    app,
    config=TORTOISE_ORM,
    generate_schemas=True,
    add_exception_handlers=True,
)


if __name__ == '__main__':
    import os
    import sys

    # 直接运行本文件时（如 PyCharm 点 Run，工作目录是 app/），
    # 把项目根目录加进 sys.path，保证 "app.models" 能被导入
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

    import uvicorn

    uvicorn.run('app.main19:app', host='127.0.0.1', port=8000, reload=True)

