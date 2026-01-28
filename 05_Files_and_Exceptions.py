# ============================================
# Python 学习第五阶段：文件和异常处理
# ============================================

# 1. 文件读写
# ============================================
print("=== 1. 文件读写 ===\n")

# 写入文件
print("写入文件示例：")
with open("example.txt", "w", encoding="utf-8") as f:
    f.write("这是第一行\n")
    f.write("这是第二行\n")
    f.write("这是第三行\n")
print("文件已写入")

# 读取整个文件
print("\n读取整个文件：")
with open("example.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)

# 逐行读取
print("逐行读取：")
with open("example.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(f"  {line.strip()}")

# 读取所有行到列表
print("\n读取所有行到列表：")
with open("example.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
    print(f"总共{len(lines)}行")
    for i, line in enumerate(lines, 1):
        print(f"  第{i}行: {line.strip()}")

# 追加内容到文件
print("\n追加内容到文件：")
with open("example.txt", "a", encoding="utf-8") as f:
    f.write("这是追加的一行\n")
print("内容已追加")

# 2. 文件操作模式
# ============================================
print("\n=== 2. 文件操作模式 ===\n")

print("文件操作模式说明：")
print("'r'  - 读取（默认）")
print("'w'  - 写入（覆盖）")
print("'a'  - 追加")
print("'x'  - 创建（文件不存在时）")
print("'b'  - 二进制模式")
print("'t'  - 文本模式（默认）")
print("'+'  - 读写")

# 3. 异常处理基础
# ============================================
print("\n=== 3. 异常处理基础 ===\n")

# try-except
print("try-except 示例：")
try:
    num = int("abc")
except ValueError:
    print("错误：无法将字符串转换为整数")

# 捕获多个异常
print("\n捕获多个异常：")
try:
    result = 10 / 0
except ZeroDivisionError:
    print("错误：不能除以0")
except ValueError:
    print("错误：值错误")

# 捕获所有异常
print("\n捕获所有异常：")
try:
    x = [1, 2, 3]
    print(x[10])
except Exception as e:
    print(f"发生错误: {e}")

# 4. try-except-else-finally
# ============================================
print("\n=== 4. try-except-else-finally ===\n")

def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("错误：除数不能为0")
    else:
        print(f"{a} / {b} = {result}")
    finally:
        print("计算完成\n")

divide(10, 2)
divide(10, 0)

# 5. 常见异常类型
# ============================================
print("=== 5. 常见异常类型 ===\n")

# ValueError
print("ValueError 示例：")
try:
    int("not a number")
except ValueError as e:
    print(f"  捕获到: {e}")

# IndexError
print("\nIndexError 示例：")
try:
    lst = [1, 2, 3]
    print(lst[10])
except IndexError as e:
    print(f"  捕获到: {e}")

# KeyError
print("\nKeyError 示例：")
try:
    d = {"name": "张三"}
    print(d["age"])
except KeyError as e:
    print(f"  捕获到: {e}")

# TypeError
print("\nTypeError 示例：")
try:
    result = "hello" + 5
except TypeError as e:
    print(f"  捕获到: {e}")

# FileNotFoundError
print("\nFileNotFoundError 示例：")
try:
    with open("nonexistent.txt", "r") as f:
        content = f.read()
except FileNotFoundError as e:
    print(f"  捕获到: {e}")

# 6. 自定义异常
# ============================================
print("\n=== 6. 自定义异常 ===\n")

class AgeError(Exception):
    pass

def check_age(age):
    if age < 0:
        raise AgeError("年龄不能为负数")
    elif age < 18:
        raise AgeError("年龄必须大于等于18岁")
    else:
        print(f"年龄{age}符合要求")

print("自定义异常示例：")
try:
    check_age(-5)
except AgeError as e:
    print(f"  捕获到自定义异常: {e}")

try:
    check_age(15)
except AgeError as e:
    print(f"  捕获到自定义异常: {e}")

try:
    check_age(25)
except AgeError as e:
    print(f"  捕获到自定义异常: {e}")

# 7. 实际应用示例
# ============================================
print("\n=== 7. 实际应用示例 ===\n")

# 示例1：安全的用户输入
print("示例1：安全的用户输入")
def get_positive_integer(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("请输入正整数")
                continue
            return value
        except ValueError:
            print("请输入有效的整数")

# 示例2：读取CSV文件并处理
print("\n示例2：读取和处理数据文件")

# 创建一个示例CSV文件
csv_content = """姓名,年龄,城市
张三,25,北京
李四,30,上海
王五,28,广州"""

with open("data.csv", "w", encoding="utf-8") as f:
    f.write(csv_content)

# 读取并处理
def read_csv(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            lines = f.readlines()
            if not lines:
                raise ValueError("文件为空")
            
            header = lines[0].strip().split(",")
            data = []
            for line in lines[1:]:
                values = line.strip().split(",")
                data.append(dict(zip(header, values)))
            return data
    except FileNotFoundError:
        print(f"错误：文件 {filename} 不存在")
        return None
    except Exception as e:
        print(f"读取文件时出错: {e}")
        return None

data = read_csv("data.csv")
if data:
    print("读取的数据：")
    for record in data:
        print(f"  {record}")

# 示例3：日志记录
print("\n示例3：日志记录")

def log_to_file(message, filename="log.txt"):
    try:
        with open(filename, "a", encoding="utf-8") as f:
            from datetime import datetime
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"[{timestamp}] {message}\n")
    except IOError as e:
        print(f"无法写入日志: {e}")

log_to_file("程序启动")
log_to_file("执行操作1")
log_to_file("执行操作2")
log_to_file("程序结束")

print("日志已记录到 log.txt")

# 示例4：配置文件读取
print("\n示例4：配置文件读取")

config_content = """# 配置文件
host=localhost
port=8080
debug=True
"""

with open("config.txt", "w", encoding="utf-8") as f:
    f.write(config_content)

def read_config(filename):
    config = {}
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    key, value = line.split("=")
                    config[key.strip()] = value.strip()
        return config
    except FileNotFoundError:
        print(f"配置文件 {filename} 不存在")
        return None
    except ValueError:
        print("配置文件格式错误")
        return None

config = read_config("config.txt")
if config:
    print("读取的配置：")
    for key, value in config.items():
        print(f"  {key}: {value}")

# 8. 练习题
# ============================================
print("\n=== 8. 练习题 ===\n")

# 练习1：创建一个简单的笔记应用
print("练习1：笔记应用")

def save_note(filename, note):
    try:
        with open(filename, "a", encoding="utf-8") as f:
            f.write(note + "\n")
        print(f"笔记已保存到 {filename}")
    except IOError as e:
        print(f"保存失败: {e}")

def read_notes(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            notes = f.readlines()
        return notes
    except FileNotFoundError:
        print(f"文件 {filename} 不存在")
        return []

save_note("notes.txt", "这是我的第一条笔记")
save_note("notes.txt", "这是我的第二条笔记")
notes = read_notes("notes.txt")
print("已保存的笔记：")
for i, note in enumerate(notes, 1):
    print(f"  {i}. {note.strip()}")

# 练习2：安全的数据转换
print("\n练习2：安全的数据转换")

def safe_int_convert(value):
    try:
        return int(value)
    except ValueError:
        return None

def safe_float_convert(value):
    try:
        return float(value)
    except ValueError:
        return None

test_values = ["123", "45.67", "abc", "12.34.56"]
for val in test_values:
    int_result = safe_int_convert(val)
    float_result = safe_float_convert(val)
    print(f"'{val}' -> int: {int_result}, float: {float_result}")

print("\n文件和异常处理学习完成！")
