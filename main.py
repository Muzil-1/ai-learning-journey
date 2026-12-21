# 挑战题：用另一个文件 import 自己写的 my_tools 工具箱
# 注意：这个文件要和 my_tools.py 放在同一个文件夹
# 运行的是本文件 main.py，不是 my_tools.py

from my_tools import doubling

print(doubling(5))    # 10
print(doubling(100))  # 200

# 另一种写法（效果一样，二选一即可）：
# import my_tools
# print(my_tools.doubling(5))
