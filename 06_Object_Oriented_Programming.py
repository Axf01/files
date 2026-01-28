# ============================================
# Python 学习第六阶段：面向对象编程 (OOP)
# ============================================

# 1. 类和对象的基础
# ============================================
print("=== 1. 类和对象的基础 ===\n")

# 定义一个简单的类
class Person:
    # 类属性
    species = "人类"
    
    # 构造方法
    def __init__(self, name, age):
        # 实例属性
        self.name = name
        self.age = age
    
    # 实例方法
    def introduce(self):
        print(f"我叫{self.name}，今年{self.age}岁")
    
    def birthday(self):
        self.age += 1
        print(f"{self.name}又长了一岁，现在{self.age}岁了")

# 创建对象
person1 = Person("张三", 25)
person2 = Person("李四", 30)

# 访问属性
print(f"person1的名字: {person1.name}")
print(f"person1的年龄: {person1.age}")
print(f"物种: {person1.species}")

# 调用方法
person1.introduce()
person2.introduce()

# 修改属性
person1.age = 26
person1.introduce()

# 调用方法修改属性
person1.birthday()

# 2. 属性和方法
# ============================================
print("\n=== 2. 属性和方法 ===\n")

class Student:
    def __init__(self, name, student_id, grade):
        self.name = name
        self.student_id = student_id
        self.grade = grade
        self.scores = []
    
    # 实例方法
    def add_score(self, score):
        if 0 <= score <= 100:
            self.scores.append(score)
            print(f"成绩{score}已添加")
        else:
            print("成绩必须在0-100之间")
    
    def get_average(self):
        if not self.scores:
            return 0
        return sum(self.scores) / len(self.scores)
    
    def get_info(self):
        avg = self.get_average()
        print(f"姓名: {self.name}")
        print(f"学号: {self.student_id}")
        print(f"年级: {self.grade}")
        print(f"平均成绩: {avg:.2f}")

# 创建学生对象
student = Student("王五", "2024001", "高一")
student.add_score(85)
student.add_score(90)
student.add_score(88)
student.get_info()

# 3. 特殊方法 (Magic Methods)
# ============================================
print("\n=== 3. 特殊方法 ===\n")

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    # __str__ 方法：用于 print() 和 str()
    def __str__(self):
        return f"《{self.title}》 - {self.author}"
    
    # __repr__ 方法：用于开发者调试
    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.pages})"
    
    # __len__ 方法：用于 len()
    def __len__(self):
        return self.pages
    
    # __eq__ 方法：用于比较 ==
    def __eq__(self, other):
        if isinstance(other, Book):
            return self.title == other.title and self.author == other.author
        return False
    
    # __lt__ 方法：用于比较 <
    def __lt__(self, other):
        return self.pages < other.pages

# 使用特殊方法
book1 = Book("Python编程", "张三", 500)
book2 = Book("数据科学", "李四", 400)

print(f"book1: {book1}")
print(f"book1的页数: {len(book1)}")
print(f"book1 == book2: {book1 == book2}")
print(f"book2的页数 < book1的页数: {book2 < book1}")

# 4. 继承
# ============================================
print("\n=== 4. 继承 ===\n")

# 父类
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def speak(self):
        print(f"{self.name}发出声音")
    
    def info(self):
        print(f"名字: {self.name}, 年龄: {self.age}")

# 子类
class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)  # 调用父类的构造方法
        self.breed = breed
    
    # 重写父类方法
    def speak(self):
        print(f"{self.name}汪汪叫")
    
    # 新增方法
    def fetch(self):
        print(f"{self.name}去捡球")

class Cat(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color
    
    def speak(self):
        print(f"{self.name}喵喵叫")

# 使用继承
dog = Dog("旺财", 3, "金毛")
cat = Cat("咪咪", 2, "白色")

dog.info()
dog.speak()
dog.fetch()

cat.info()
cat.speak()

# 5. 多继承
# ============================================
print("\n=== 5. 多继承 ===\n")

class Flyable:
    def fly(self):
        print("我会飞")

class Swimmable:
    def swim(self):
        print("我会游泳")

class Duck(Flyable, Swimmable):
    def __init__(self, name):
        self.name = name
    
    def quack(self):
        print(f"{self.name}呱呱叫")

duck = Duck("唐老鸭")
duck.fly()
duck.swim()
duck.quack()

# 6. 多态
# ============================================
print("\n=== 6. 多态 ===\n")

class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        import math
        return math.pi * self.radius ** 2

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height
    
    def area(self):
        return 0.5 * self.base * self.height

# 多态的应用
shapes = [
    Rectangle(5, 4),
    Circle(3),
    Triangle(6, 4)
]

print("计算各种形状的面积：")
for shape in shapes:
    print(f"{shape.__class__.__name__}的面积: {shape.area():.2f}")

# 7. 类方法和静态方法
# ============================================
print("\n=== 7. 类方法和静态方法 ===\n")

class MathUtils:
    pi = 3.14159
    
    # 静态方法：不需要访问实例或类
    @staticmethod
    def add(a, b):
        return a + b
    
    @staticmethod
    def multiply(a, b):
        return a * b
    
    # 类方法：可以访问类属性
    @classmethod
    def get_pi(cls):
        return cls.pi
    
    @classmethod
    def create_from_string(cls, data):
        a, b = map(int, data.split(","))
        return a, b

# 使用静态方法
print(f"5 + 3 = {MathUtils.add(5, 3)}")
print(f"5 * 3 = {MathUtils.multiply(5, 3)}")

# 使用类方法
print(f"π的值: {MathUtils.get_pi()}")
a, b = MathUtils.create_from_string("10,20")
print(f"从字符串创建: a={a}, b={b}")

# 8. 属性装饰器
# ============================================
print("\n=== 8. 属性装饰器 ===\n")

class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    
    # 使用 @property 装饰器
    @property
    def celsius(self):
        return self._celsius
    
    @property
    def fahrenheit(self):
        return self._celsius * 9/5 + 32
    
    # 使用 @setter 装饰器
    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            print("温度不能低于绝对零度")
        else:
            self._celsius = value

temp = Temperature(25)
print(f"摄氏度: {temp.celsius}°C")
print(f"华氏度: {temp.fahrenheit}°F")

temp.celsius = 30
print(f"修改后摄氏度: {temp.celsius}°C")
print(f"修改后华氏度: {temp.fahrenheit}°F")

# 9. 实际应用示例
# ============================================
print("\n=== 9. 实际应用示例 ===\n")

# 示例1：银行账户系统
print("示例1：银行账户系统")

class BankAccount:
    def __init__(self, account_number, owner, balance=0):
        self.account_number = account_number
        self.owner = owner
        self.balance = balance
        self.transactions = []
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"存入: +{amount}")
            print(f"存入{amount}元，余额: {self.balance}元")
        else:
            print("存入金额必须大于0")
    
    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            self.transactions.append(f"取出: -{amount}")
            print(f"取出{amount}元，余额: {self.balance}元")
        else:
            print("取出金额无效或余额不足")
    
    def get_balance(self):
        return self.balance
    
    def show_transactions(self):
        print(f"账户 {self.account_number} 的交易记录：")
        for transaction in self.transactions:
            print(f"  {transaction}")

account = BankAccount("123456", "张三", 1000)
account.deposit(500)
account.withdraw(200)
account.withdraw(100)
account.show_transactions()
print(f"当前余额: {account.get_balance()}元\n")

# 示例2：员工管理系统
print("示例2：员工管理系统")

class Employee:
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary
    
    def get_info(self):
        return f"{self.name} (ID: {self.employee_id}) - 工资: {self.salary}元"

class Manager(Employee):
    def __init__(self, name, employee_id, salary, department):
        super().__init__(name, employee_id, salary)
        self.department = department
        self.subordinates = []
    
    def add_subordinate(self, employee):
        self.subordinates.append(employee)
    
    def get_info(self):
        info = super().get_info()
        info += f" - 部门: {self.department}"
        return info

# 创建员工
emp1 = Employee("李四", "001", 5000)
emp2 = Employee("王五", "002", 4500)
manager = Manager("张三", "M001", 8000, "技术部")

manager.add_subordinate(emp1)
manager.add_subordinate(emp2)

print(manager.get_info())
print("下属员工：")
for emp in manager.subordinates:
    print(f"  {emp.get_info()}")

# 10. 练习题
# ============================================
print("\n=== 10. 练习题 ===\n")

# 练习1：创建一个简单的汽车类
print("练习1：汽车类")

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self.speed = 0
    
    def accelerate(self, amount):
        self.speed += amount
        print(f"{self.brand} {self.model} 加速到 {self.speed} km/h")
    
    def brake(self, amount):
        self.speed = max(0, self.speed - amount)
        print(f"{self.brand} {self.model} 减速到 {self.speed} km/h")
    
    def __str__(self):
        return f"{self.year}年 {self.brand} {self.model}"

car = Car("宝马", "X5", 2023)
print(car)
car.accelerate(50)
car.accelerate(30)
car.brake(20)

print("\n面向对象编程学习完成！")
