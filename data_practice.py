# 数据处理作业：NumPy + Pandas

# ========== 第一部分：NumPy ==========
import numpy as np

a = np.array([5, 10, 15, 20])
print("=== NumPy ===")
print("原数组 a：", a)
print("a * 2：", a * 2)          # 每个元素都乘 2（向量化，不用写循环）
print("平均值 a.mean()：", a.mean())
print("形状 a.shape：", a.shape)  # (4,) 表示一维、4 个元素


# ========== 第二部分：Pandas ==========
import pandas as pd

# 用今天的 df：三人，name / age / city
df = pd.DataFrame({
    "name": ["张三", "李四", "王五"],
    "age": [22, 18, 25],
    "city": ["北京", "上海", "广州"],
})
print("\n=== Pandas：原始 df ===")
print(df)

# 只看 name 和 age 两列
print("\n只看 name 和 age 两列：")
print(df[["name", "age"]])

# 筛选出 age >= 19 的人
print("\n筛选 age >= 19：")
print(df[df["age"] >= 19])

# 算平均年龄
print("\n平均年龄：", df["age"].mean())


# ========== 第三部分：挑战题 ==========
print("\n=== 挑战题：存成 CSV 再读回来 ===")
df.to_csv("users.csv", index=False, encoding="utf-8-sig")  # 存文件
df_read = pd.read_csv("users.csv")                          # 读回来
print(df_read)
print("\n数据是否一致：", df.equals(df_read))
