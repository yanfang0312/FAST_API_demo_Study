from tortoise import fields
from tortoise.models import Model

class User(Model):
    """示例模型：users 表"""

    id = fields.IntField(primary_key=True)
    username = fields.CharField(max_length=32, unique=True, description="用户名")
    password = fields.CharField(max_length=128, description="密码")
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "users"
