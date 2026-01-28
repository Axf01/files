# ============================================
# Python 学习第一阶段：基础知识
# ============================================

# 1. 打印输出 - 最基础的操作
# ============================================
print("欢迎学习Python！")
print("这是我的第一个Python程序")

# 2. 注释
# ============================================
# 这是单行注释，用 # 开头
# Python会忽略注释，注释是给人看的

"""
这是多行注释
可以跨越多行
用三个引号包围
"""

# 3. 变量和数据类型
# ============================================
# 变量是存储数据的容器，不需要声明类型

# 整数 (int)
age = 25
print("年龄:", age)
print("年龄的类型:", type(age))

# 浮点数 (float)
height = 1.75
print("身高:", height)
print("身高的类型:", type(height))

# 字符串 (str)
name = "张三"
print("名字:", name)
print("名字的类型:", type(name))

# 布尔值 (bool)
is_student = True
print("是学生吗:", is_student)
print("布尔值的类型:", type(is_student))

# 4. 基本运算符
# ============================================
print("\n--- 算术运算符 ---")
a = 10
b = 3

print(f"{a} + {b} = {a + b}")      # 加法
print(f"{a} - {b} = {a - b}")      # 减法
print(f"{a} * {b} = {a * b}")      # 乘法
print(f"{a} / {b} = {a / b}")      # 除法（结果是浮点数）
print(f"{a} // {b} = {a // b}")    # 整除（结果是整数）
print(f"{a} % {b} = {a % b}")      # 取余
print(f"{a} ** {b} = {a ** b}")    # 幂运算

print("\n--- 比较运算符 ---")
print(f"{a} > {b}: {a > b}")       # 大于
print(f"{a} < {b}: {a < b}")       # 小于
print(f"{a} == {b}: {a == b}")     # 等于
print(f"{a} != {b}: {a != b}")     # 不等于
print(f"{a} >= {b}: {a >= b}")     # 大于等于
print(f"{a} <= {b}: {a <= b}")     # 小于等于

print("\n--- 逻辑运算符 ---")
x = True
y = False
print(f"{x} and {y} = {x and y}")  # 与
print(f"{x} or {y} = {x or y}")    # 或
print(f"not {x} = {not x}")        # 非

# 5. 字符串操作
# ============================================
print("\n--- 字符串操作 ---")
str1 = "Hello"
str2 = "Python"

# 字符串拼接
result = str1 + " " + str2
print("拼接:", result)

# 字符串重复
print("重复:", str1 * 3)

# 字符串长度
print("长度:", len(str1))

# 字符串索引（从0开始）
print("第一个字符:", str1[0])
print("最后一个字符:", str1[-1])

# 字符串切片
print("切片 [1:4]:", str1[1:4])

# 字符串方法
print("大写:", str1.upper())
print("小写:", str1.lower())
print("首字母大写:", str1.capitalize())

# 6. 输入和输出
# ============================================
print("\n--- 输入和输出 ---")
# input() 函数用来获取用户输入
# 注意：这里注释掉了，因为运行脚本时不能交互
# user_name = input("请输入你的名字: ")
# print(f"你好, {user_name}!")

# 我们用示例代替
user_name = "小王"
print(f"你好, {user_name}!")

# 7. 类型转换
# ============================================
print("\n--- 类型转换 ---")
num_str = "123"
num_int = int(num_str)
print(f"字符串 '{num_str}' 转换为整数: {num_int}")

num_float = float("3.14")
print(f"字符串 '3.14' 转换为浮点数: {num_float}")

num_to_str = str(456)
print(f"整数 456 转换为字符串: '{num_to_str}'")

# 8. 格式化字符串
# ============================================
print("\n--- 格式化字符串 ---")
name = "李四"
age = 30
score = 95.5

# 方法1：f-string（推荐，Python 3.6+）
print(f"我叫{name}，今年{age}岁，成绩是{score}")

# 方法2：format()
print("我叫{}，今年{}岁，成绩是{}".format(name, age, score))

# 方法3：%操作符（较旧的方式）
print("我叫%s，今年%d岁，成绩是%.1f" % (name, age, score))

# 9. 常用的内置函数
# ============================================
print("\n--- 常用内置函数 ---")
print("abs(-10) =", abs(-10))           # 绝对值
print("max(1, 5, 3) =", max(1, 5, 3))   # 最大值
print("min(1, 5, 3) =", min(1, 5, 3))   # 最小值
print("round(3.7) =", round(3.7))       # 四舍五入
print("pow(2, 3) =", pow(2, 3))         # 幂运算

# 10. 练习题
# ============================================
print("\n--- 练习题 ---")
print("练习1：计算圆的面积")
import math
radius = 5
area = math.pi * radius ** 2
print(f"半径为{radius}的圆的面积是: {area:.2f}")

print("\nPython基础知识学习完成！")
