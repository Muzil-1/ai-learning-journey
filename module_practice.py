# 模块练习：学会用别人写好的工具

# 第 1 题：import random —— 随机出一个数
import random

num = random.randint(1, 100)
print("随机数：", num)

# 第 2 题：import math —— 开方和圆周率
import math

print("81 的平方根：", math.sqrt(81))
print("圆周率：", math.pi)

# 第 3 题：from random import choice —— 随机选一个颜色
from random import choice

colors = ["红", "黄", "蓝"]
pick = choice(colors)
print("随机颜色：", pick)
