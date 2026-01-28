# ============================================
# Python 学习第三阶段：数据结构
# ============================================

# 1. 列表 (List)
# ============================================
print("=== 1. 列表 (List) ===\n")

# 创建列表
fruits = ["苹果", "香蕉", "橙子", "葡萄"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]

print("水果列表:", fruits)
print("数字列表:", numbers)
print("混合列表:", mixed)

# 访问列表元素
print("\n访问列表元素：")
print("第一个水果:", fruits[0])
print("最后一个水果:", fruits[-1])
print("第二个到第四个:", fruits[1:4])

# 列表长度
print("\n列表长度:", len(fruits))

# 修改列表元素
print("\n修改列表元素：")
fruits[0] = "梨"
print("修改后:", fruits)

# 添加元素
print("\n添加元素：")
fruits.append("西瓜")
print("append后:", fruits)

fruits.insert(1, "桃子")
print("insert后:", fruits)

# 删除元素
print("\n删除元素：")
fruits.remove("桃子")
print("remove后:", fruits)

popped = fruits.pop()
print(f"pop后: {fruits}, 弹出的元素: {popped}")

# 列表排序
print("\n列表排序：")
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
print("原列表:", numbers)
numbers.sort()
print("排序后:", numbers)

# 列表反转
numbers.reverse()
print("反转后:", numbers)

# 列表复制
print("\n列表复制：")
list1 = [1, 2, 3]
list2 = list1.copy()
list2.append(4)
print("list1:", list1)
print("list2:", list2)

# 列表推导式
print("\n列表推导式：")
squares = [x**2 for x in range(1, 6)]
print("1到5的平方:", squares)

evens = [x for x in range(1, 11) if x % 2 == 0]
print("1到10的偶数:", evens)

# 2. 元组 (Tuple)
# ============================================
print("\n=== 2. 元组 (Tuple) ===\n")

# 创建元组
point = (3, 4)
colors = ("红", "绿", "蓝")
single = (42,)  # 单元素元组需要逗号

print("点坐标:", point)
print("颜色:", colors)
print("单元素元组:", single)

# 访问元组元素
print("\n访问元组元素：")
print("第一个颜色:", colors[0])
print("最后一个颜色:", colors[-1])

# 元组长度
print("元组长度:", len(colors))

# 元组是不可变的
print("\n元组是不可变的：")
try:
    colors[0] = "黄"
except TypeError as e:
    print(f"错误: {e}")

# 元组拆包
print("\n元组拆包：")
x, y = point
print(f"x={x}, y={y}")

a, b, c = colors
print(f"a={a}, b={b}, c={c}")

# 3. 字典 (Dictionary)
# ============================================
print("\n=== 3. 字典 (Dictionary) ===\n")

# 创建字典
person = {
    "name": "张三",
    "age": 25,
    "city": "北京",
    "job": "工程师"
}

print("人物信息:", person)

# 访问字典值
print("\n访问字典值：")
print("名字:", person["name"])
print("年龄:", person["age"])

# 使用 get() 方法（更安全）
print("城市:", person.get("city"))
print("国家:", person.get("country", "未知"))

# 修改字典值
print("\n修改字典值：")
person["age"] = 26
print("修改后:", person)

# 添加新键值对
print("\n添加新键值对：")
person["phone"] = "13800138000"
print("添加后:", person)

# 删除键值对
print("\n删除键值对：")
del person["phone"]
print("删除后:", person)

# 字典的键、值、项
print("\n字典的键、值、项：")
print("所有键:", list(person.keys()))
print("所有值:", list(person.values()))
print("所有项:", list(person.items()))

# 遍历字典
print("\n遍历字典：")
for key, value in person.items():
    print(f"{key}: {value}")

# 字典推导式
print("\n字典推导式：")
squares_dict = {x: x**2 for x in range(1, 6)}
print("平方字典:", squares_dict)

# 4. 集合 (Set)
# ============================================
print("\n=== 4. 集合 (Set) ===\n")

# 创建集合
colors_set = {"红", "绿", "蓝"}
numbers_set = {1, 2, 3, 4, 5}

print("颜色集合:", colors_set)
print("数字集合:", numbers_set)

# 添加元素
print("\n添加元素：")
colors_set.add("黄")
print("添加后:", colors_set)

# 删除元素
print("\n删除元素：")
colors_set.remove("黄")
print("删除后:", colors_set)

# 集合操作
print("\n集合操作：")
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print("set1:", set1)
print("set2:", set2)
print("并集:", set1 | set2)
print("交集:", set1 & set2)
print("差集:", set1 - set2)
print("对称差:", set1 ^ set2)

# 检查元素
print("\n检查元素：")
print("1在set1中:", 1 in set1)
print("10在set1中:", 10 in set1)

# 5. 数据结构的选择
# ============================================
print("\n=== 5. 数据结构的选择 ===\n")

print("列表 (List):")
print("- 有序，可修改")
print("- 用于存储多个相关的值")
print("- 支持索引和切片")

print("\n元组 (Tuple):")
print("- 有序，不可修改")
print("- 用于保护数据不被修改")
print("- 可作为字典的键")

print("\n字典 (Dictionary):")
print("- 无序，键值对")
print("- 用于存储关联数据")
print("- 快速查找")

print("\n集合 (Set):")
print("- 无序，唯一元素")
print("- 用于去重和集合运算")
print("- 快速成员检查")

# 6. 实际应用示例
# ============================================
print("\n=== 6. 实际应用示例 ===\n")

# 示例1：学生成绩管理
print("示例1：学生成绩管理")
students = {
    "张三": [85, 90, 88],
    "李四": [92, 88, 95],
    "王五": [78, 82, 80]
}

for name, scores in students.items():
    avg = sum(scores) / len(scores)
    print(f"{name}的平均成绩: {avg:.2f}")

# 示例2：去重
print("\n示例2：去重")
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
unique = list(set(numbers))
print(f"原列表: {numbers}")
print(f"去重后: {sorted(unique)}")

# 示例3：统计单词频率
print("\n示例3：统计单词频率")
text = "python python java python java java java"
words = text.split()
word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1
print(f"文本: {text}")
print(f"词频: {word_count}")

# 示例4：嵌套数据结构
print("\n示例4：嵌套数据结构")
company = {
    "name": "科技公司",
    "departments": [
        {"name": "技术部", "employees": 10},
        {"name": "销售部", "employees": 5},
        {"name": "人力资源部", "employees": 3}
    ]
}
print(f"公司: {company['name']}")
for dept in company['departments']:
    print(f"  {dept['name']}: {dept['employees']}人")

# 7. 练习题
# ============================================
print("\n=== 7. 练习题 ===\n")

print("练习1：找出列表中的最大值和最小值")
nums = [3, 7, 2, 9, 1, 5]
print(f"列表: {nums}")
print(f"最大值: {max(nums)}, 最小值: {min(nums)}")

print("\n练习2：反转列表")
original = [1, 2, 3, 4, 5]
reversed_list = original[::-1]
print(f"原列表: {original}")
print(f"反转后: {reversed_list}")

print("\n练习3：合并两个字典")
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged = {**dict1, **dict2}
print(f"dict1: {dict1}")
print(f"dict2: {dict2}")
print(f"合并后: {merged}")

print("\n数据结构学习完成！")
