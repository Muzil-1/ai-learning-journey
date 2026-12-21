# SQL 作业：users 表的增删改查（用 Python 自带的 sqlite3）
import sqlite3

# 连接数据库（会在当前文件夹生成一个 users.db 文件）
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

# 每次运行都先删掉旧表再重建，保证每次结果一样
cursor.execute("DROP TABLE IF EXISTS users")

# 建表语句
create_sql = """
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    city TEXT
)
"""
cursor.execute(create_sql)
print("=== 建表完成 ===")


def show_all(title):
    """打印当前表里所有数据"""
    print("\n--- " + title + " ---")
    rows = cursor.execute("SELECT id, name, age, city FROM users").fetchall()
    for row in rows:
        print(row)


# 第 1 题：插入 3 条自己的数据
cursor.execute("INSERT INTO users (name, age, city) VALUES ('张三', 22, '北京')")
cursor.execute("INSERT INTO users (name, age, city) VALUES ('李四', 18, '上海')")
cursor.execute("INSERT INTO users (name, age, city) VALUES ('王五', 25, '广州')")
conn.commit()
show_all("第1题：插入 3 条后")

# 第 2 题：查出年龄大于 20 的人
print("\n--- 第2题：年龄 > 20 的人 ---")
rows = cursor.execute("SELECT name, age, city FROM users WHERE age > 20").fetchall()
for row in rows:
    print(row)

# 第 3 题：把张三的城市改成深圳，再查一遍确认
cursor.execute("UPDATE users SET city = '深圳' WHERE name = '张三'")
conn.commit()
show_all("第3题：把张三城市改成深圳后")

# 第 4 题：删掉李四，再查一遍确认
cursor.execute("DELETE FROM users WHERE name = '李四'")
conn.commit()
show_all("第4题：删除李四后")

conn.close()
