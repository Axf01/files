# ============================================
# Python 学习第二阶段：控制流
# ============================================

# 1. 条件语句 - if/elif/else
# ============================================
print("=== 1. 条件语句 ===\n")

# 基本的 if 语句
age = 18
if age >= 18:
    print("你已经成年了")

# if-else 语句
score = 75
if score >= 60:
    print("及格了")
else:
    print("没有及格")

# if-elif-else 语句
grade = 85
if grade >= 90:
    print("等级：A")
elif grade >= 80:
    print("等级：B")
elif grade >= 70:
    print("等级：C")
else:
    print("等级：D")

# 嵌套条件语句
age = 25
has_license = True
if age >= 18:
    if has_license:
        print("可以开车")
    else:
        print("需要先考驾照")
else:
    print("年龄不足，不能开车")

# 2. 逻辑运算符在条件中的应用
# ============================================
print("\n=== 2. 逻辑运算符 ===\n")

age = 25
income = 5000

# and 运算符
if age >= 18 and income >= 3000:
    print("符合贷款条件")

# or 运算符
if age < 18 or income < 1000:
    print("需要特殊审批")

# not 运算符
is_weekend = False
if not is_weekend:
    print("今天是工作日")

# 3. for 循环
# ============================================
print("\n=== 3. for 循环 ===\n")

# 基本的 for 循环
print("打印1到5：")
for i in range(1, 6):
    print(i, end=" ")
print()

# 遍历列表
fruits = ["苹果", "香蕉", "橙子"]
print("\n水果列表：")
for fruit in fruits:
    print(f"- {fruit}")

# 使用 enumerate 获取索引和值
print("\n带索引的遍历：")
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# 嵌套循环
print("\n九九乘法表（部分）：")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i}*{j}={i*j}", end="  ")
    print()

# 4. while 循环
# ============================================
print("\n=== 4. while 循环 ===\n")

# 基本的 while 循环
count = 1
print("使用while循环打印1到5：")
while count <= 5:
    print(count, end=" ")
    count += 1
print()

# while 循环的实际应用
print("\n猜数字游戏（简化版）：")
secret = 5
guess = 0
attempts = 0
while guess != secret:
    guess = int(input("请猜一个1-10的数字: ") if attempts == 0 else "5")  # 简化处理
    attempts += 1
    if guess < secret:
        print("太小了")
    elif guess > secret:
        print("太大了")
    else:
        print(f"恭喜你！猜对了！用了{attempts}次")
    if attempts >= 3:  # 防止无限循环
        break

# 5. break 和 continue
# ============================================
print("\n=== 5. break 和 continue ===\n")

# break：跳出循环
print("使用break：")
for i in range(1, 11):
    if i == 5:
        print("遇到5，跳出循环")
        break
    print(i, end=" ")
print()

# continue：跳过当前迭代
print("\n使用continue（跳过偶数）：")
for i in range(1, 11):
    if i % 2 == 0:
        continue
    print(i, end=" ")
print()

# 6. 循环中的 else
# ============================================
print("\n=== 6. 循环中的 else ===\n")

# for-else：当循环正常完成时执行else
print("for-else示例：")
for i in range(1, 4):
    print(i)
else:
    print("循环正常完成")

# 当使用break时，else不执行
print("\n带break的for-else：")
for i in range(1, 10):
    if i == 3:
        print("遇到3，跳出")
        break
    print(i)
else:
    print("这行不会执行")

# 7. 实际应用示例
# ============================================
print("\n=== 7. 实际应用示例 ===\n")

# 示例1：计算1到100的和
print("计算1到100的和：")
total = 0
for i in range(1, 101):
    total += i
print(f"结果：{total}")

# 示例2：找出列表中的最大值
print("\n找出列表中的最大值：")
numbers = [3, 7, 2, 9, 1, 5]
max_num = numbers[0]
for num in numbers:
    if num > max_num:
        max_num = num
print(f"最大值：{max_num}")

# 示例3：检查是否是质数
print("\n检查是否是质数：")
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

for num in [2, 3, 4, 5, 6, 7, 8, 9, 10]:
    if is_prime(num):
        print(f"{num}是质数")

# 示例4：打印菱形图案
print("\n打印菱形图案：")
n = 5
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))
for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "*" * (2 * i - 1))

# 8. 练习题
# ============================================
print("\n=== 8. 练习题 ===\n")

print("练习1：打印1到20中的所有偶数")
for i in range(1, 21):
    if i % 2 == 0:
        print(i, end=" ")
print()

print("\n练习2：计算阶乘（5!）")
n = 5
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print(f"{n}! = {factorial}")

print("\n练习3：打印乘法表")
for i in range(1, 10):
    for j in range(1, 10):
        print(f"{i*j:2d}", end=" ")
    print()

print("\n控制流学习完成！")
