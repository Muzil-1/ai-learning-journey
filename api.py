# 我的第一个真接口：用 FastAPI 把代码包成能被浏览器访问的服务
# 运行方法：终端敲 uvicorn api:app --reload
# 然后浏览器打开 http://127.0.0.1:8000/docs 看自动文档

from fastapi import FastAPI

# 造一个"餐厅"（应用）
app = FastAPI()

# ===== 接口1：打招呼 =====
# 访问 http://127.0.0.1:8000/hello 就能看到返回内容
@app.get("/hello")
def hello():
    return {"message": "你好，AI 世界"}


# ===== 接口2：翻倍（用你之前写的 doubling 逻辑）=====
# {n} 是路径参数，会填到网址里，比如 /doubling/7
@app.get("/doubling/{n}")
def doubling(n: int):          # n: int 声明它是整数，FastAPI 会自动检查
    return {"输入": n, "结果": n * 2}


# ===== 接口3：带查询参数的问候 =====
# 访问 /greet?name=小明
@app.get("/greet")
def greet(name: str = "朋友"):   # 默认值"朋友"：不传 name 时用它
    return {"message": "你好，" + name}


# ===== 接口4：返回用户列表（用你 data_practice.py 里的数据）=====
# 访问 /users
users = [
    {"name": "张三", "age": 22, "city": "北京"},
    {"name": "李四", "age": 18, "city": "上海"},
    {"name": "王五", "age": 25, "city": "广州"},
]

@app.get("/users")
def get_users():
    return users


# ===== 接口5：按名字查用户 =====
# 访问 /users/张三
@app.get("/users/{name}")
def get_user(name: str):
    for u in users:
        if u["name"] == name:
            return u
    return {"error": "没找到这个人"}
