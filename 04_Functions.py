# ============================================
# Python 学习第四阶段：函数
# ============================================

# 1. 函数的基础
# ============================================
print("=== 1. 函数的基础 ===\n")

# 最简单的函数
def greet():
    print("你好！")

greet()

# 带参数的函数
def greet_person(name):
    print(f"你好，{name}！")

greet_person("张三")
greet_person("李四")

# 带返回值的函数
def add(a, b):
    return a + b

result = add(5, 3)
print(f"5 + 3 = {result}")

# 2. 函数参数
# ============================================
print("\n=== 2. 函数参数 ===\n")

# 位置参数
def introduce(name, age, city):
    print(f"我叫{name}，今年{age}岁，来自{city}")

introduce("王五", 28, "上海")

# 默认参数
def greet_with_default(name, greeting="你好"):
    print(f"{greeting}，{name}！")

greet_with_default("小明")
greet_with_default("小红", "早上好")

# 关键字参数
def describe_person(name, age, job):
    print(f"{name}是一个{age}岁的{job}")

describe_person(name="张三", job="工程师", age=25)
describe_person(age=30, name="李四", job="设计师")

# 可变长度参数 (*args)
def sum_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total

print(f"sum_numbers(1, 2, 3) = {sum_numbers(1, 2, 3)}")
print(f"sum_numbers(1, 2, 3, 4, 5) = {sum_numbers(1, 2, 3, 4, 5)}")

# 关键字可变长度参数 (**kwargs)
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print("\n打印信息：")
print_info(name="张三", age=25, city="北京")

# 3. 函数的返回值
# ============================================
print("\n=== 3. 函数的返回值 ===\n")

# 返回单个值
def square(x):
    return x ** 2

print(f"square(5) = {square(5)}")

# 返回多个值
def get_min_max(numbers):
    return min(numbers), max(numbers)

min_val, max_val = get_min_max([3, 7, 2, 9, 1])
print(f"最小值: {min_val}, 最大值: {max_val}")

# 返回字典
def get_person_info():
    return {
        "name": "张三",
        "age": 25,
        "city": "北京"
    }

info = get_person_info()
print(f"人物信息: {info}")

# 4. 作用域
# ============================================
print("\n=== 4. 作用域 ===\n")

# 全局变量
global_var = "我是全局变量"

def show_global():
    print(global_var)

show_global()

# 局部变量
def local_scope():
    local_var = "我是局部变量"
    print(local_var)

local_scope()
# print(local_var)  # 这会报错，因为local_var只在函数内有效

# 修改全局变量
counter = 0

def increment():
    global counter
    counter += 1
    print(f"计数器: {counter}")

increment()
increment()
increment()

# 5. 递归
# ============================================
print("\n=== 5. 递归 ===\n")

# 阶乘
def factorial(n):
    if n <= 1:
        return 1
    else:
        return n * factorial(n - 1)

print(f"5的阶乘: {factorial(5)}")
print(f"10的阶乘: {factorial(10)}")

# 斐波那契数列
def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

print("\n斐波那契数列（前10项）:")
for i in range(10):
    print(fibonacci(i), end=" ")
print()

# 6. Lambda 函数
# ============================================
print("\n=== 6. Lambda 函数 ===\n")

# 基本的 lambda 函数
square_lambda = lambda x: x ** 2
print(f"lambda x: x**2 应用到5: {square_lambda(5)}")

# 在 map 中使用 lambda
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
print(f"原列表: {numbers}")
print(f"平方后: {squared}")

# 在 filter 中使用 lambda
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"偶数: {evens}")

# 在 sorted 中使用 lambda
students = [
    {"name": "张三", "score": 85},
    {"name": "李四", "score": 92},
    {"name": "王五", "score": 78}
]
sorted_students = sorted(students, key=lambda s: s["score"], reverse=True)
print("\n按成绩排序:")
for student in sorted_students:
    print(f"  {student['name']}: {student['score']}")

# 7. 装饰器简介
# ============================================
print("\n=== 7. 装饰器简介 ===\n")

# 简单的装饰器
def my_decorator(func):
    def wrapper():
        print("函数执行前")
        func()
        print("函数执行后")
    return wrapper

@my_decorator
def say_hello():
    print("你好！")

say_hello()

# 带参数的装饰器
def decorator_with_args(func):
    def wrapper(*args, **kwargs):
        print(f"调用函数: {func.__name__}")
        print(f"参数: {args}, {kwargs}")
        result = func(*args, **kwargs)
        print(f"返回值: {result}")
        return result
    return wrapper

@decorator_with_args
def add_numbers(a, b):
    return a + b

add_numbers(5, 3)

# 8. 实际应用示例
# ============================================
print("\n=== 8. 实际应用示例 ===\n")

# 示例1：计算器
def calculator(a, b, operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b != 0:
            return a / b
        else:
            return "错误：除数不能为0"
    else:
        return "错误：未知操作"

print("计算器示例:")
print(f"10 + 5 = {calculator(10, 5, '+')}")
print(f"10 - 5 = {calculator(10, 5, '-')}")
print(f"10 * 5 = {calculator(10, 5, '*')}")
print(f"10 / 5 = {calculator(10, 5, '/')}")

# 示例2：检查密码强度
def check_password_strength(password):
    strength = 0
    
    if len(password) >= 8:
        strength += 1
    if any(c.isupper() for c in password):
        strength += 1
    if any(c.islower() for c in password):
        strength += 1
    if any(c.isdigit() for c in password):
        strength += 1
    if any(c in "!@#$%^&*" for c in password):
        strength += 1
    
    levels = ["非常弱", "弱", "中等", "强", "非常强"]
    return levels[strength]

print("\n密码强度检查:")
passwords = ["123", "password", "Pass123", "Pass123!@#"]
for pwd in passwords:
    print(f"'{pwd}' 的强度: {check_password_strength(pwd)}")

# 示例3：数据处理函数
def process_data(data, operation="sum"):
    if operation == "sum":
        return sum(data)
    elif operation == "avg":
        return sum(data) / len(data) if data else 0
    elif operation == "max":
        return max(data) if data else None
    elif operation == "min":
        return min(data) if data else None
    else:
        return None

print("\n数据处理:")
data = [10, 20, 30, 40, 50]
print(f"数据: {data}")
print(f"求和: {process_data(data, 'sum')}")
print(f"平均值: {process_data(data, 'avg')}")
print(f"最大值: {process_data(data, 'max')}")
print(f"最小值: {process_data(data, 'min')}")

# 9. 练习题
# ============================================
print("\n=== 9. 练习题 ===\n")

# 练习1：编写一个函数，检查一个数是否是质数
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print("练习1：检查质数")
for num in [2, 3, 4, 5, 6, 7, 8, 9, 10]:
    if is_prime(num):
        print(f"{num}是质数")

# 练习2：编写一个函数，反转字符串
def reverse_string(s):
    return s[::-1]

print("\n练习2：反转字符串")
test_str = "Hello Python"
print(f"原字符串: {test_str}")
print(f"反转后: {reverse_string(test_str)}")

# 练习3：编写一个函数，计算列表中所有数字的乘积
def multiply_all(numbers):
    result = 1
    for num in numbers:
        result *= num
    return result

print("\n练习3：计算乘积")
nums = [2, 3, 4, 5]
print(f"列表: {nums}")
print(f"乘积: {multiply_all(nums)}")

print("\n函数学习完成！")
