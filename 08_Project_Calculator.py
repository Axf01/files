# ============================================
# Python 实战项目2：科学计算器
# ============================================

import math
import re

class Calculator:
    """科学计算器类"""
    
    def __init__(self):
        self.history = []
        self.last_result = 0
    
    def add(self, a, b):
        """加法"""
        result = a + b
        self.record(f"{a} + {b} = {result}")
        return result
    
    def subtract(self, a, b):
        """减法"""
        result = a - b
        self.record(f"{a} - {b} = {result}")
        return result
    
    def multiply(self, a, b):
        """乘法"""
        result = a * b
        self.record(f"{a} * {b} = {result}")
        return result
    
    def divide(self, a, b):
        """除法"""
        if b == 0:
            raise ValueError("除数不能为0")
        result = a / b
        self.record(f"{a} / {b} = {result}")
        return result
    
    def power(self, base, exponent):
        """幂运算"""
        result = base ** exponent
        self.record(f"{base} ^ {exponent} = {result}")
        return result
    
    def square_root(self, x):
        """平方根"""
        if x < 0:
            raise ValueError("不能对负数求平方根")
        result = math.sqrt(x)
        self.record(f"√{x} = {result}")
        return result
    
    def factorial(self, n):
        """阶乘"""
        if n < 0:
            raise ValueError("阶乘的参数不能为负数")
        result = math.factorial(int(n))
        self.record(f"{n}! = {result}")
        return result
    
    def sine(self, x):
        """正弦（弧度）"""
        result = math.sin(x)
        self.record(f"sin({x}) = {result}")
        return result
    
    def cosine(self, x):
        """余弦（弧度）"""
        result = math.cos(x)
        self.record(f"cos({x}) = {result}")
        return result
    
    def tangent(self, x):
        """正切（弧度）"""
        result = math.tan(x)
        self.record(f"tan({x}) = {result}")
        return result
    
    def logarithm(self, x, base=10):
        """对数"""
        if x <= 0:
            raise ValueError("对数的参数必须大于0")
        result = math.log(x, base)
        self.record(f"log_{base}({x}) = {result}")
        return result
    
    def natural_log(self, x):
        """自然对数"""
        if x <= 0:
            raise ValueError("对数的参数必须大于0")
        result = math.log(x)
        self.record(f"ln({x}) = {result}")
        return result
    
    def absolute_value(self, x):
        """绝对值"""
        result = abs(x)
        self.record(f"|{x}| = {result}")
        return result
    
    def record(self, operation):
        """记录操作"""
        self.history.append(operation)
        print(f"结果: {operation}")
    
    def show_history(self):
        """显示历史记录"""
        if not self.history:
            print("没有历史记录")
            return
        
        print("\n" + "="*50)
        print("计算历史")
        print("="*50)
        for i, operation in enumerate(self.history, 1):
            print(f"{i}. {operation}")
        print("="*50 + "\n")
    
    def clear_history(self):
        """清空历史记录"""
        self.history = []
        print("历史记录已清空")
    
    def evaluate_expression(self, expression):
        """计算表达式"""
        try:
            # 简单的表达式计算
            result = eval(expression)
            self.record(f"{expression} = {result}")
            self.last_result = result
            return result
        except Exception as e:
            print(f"计算错误: {e}")
            return None


class AdvancedCalculator(Calculator):
    """高级计算器类"""
    
    def gcd(self, a, b):
        """最大公约数"""
        result = math.gcd(int(a), int(b))
        self.record(f"gcd({a}, {b}) = {result}")
        return result
    
    def lcm(self, a, b):
        """最小公倍数"""
        result = (int(a) * int(b)) // math.gcd(int(a), int(b))
        self.record(f"lcm({a}, {b}) = {result}")
        return result
    
    def percentage(self, part, whole):
        """百分比"""
        result = (part / whole) * 100
        self.record(f"{part}/{whole} = {result}%")
        return result
    
    def compound_interest(self, principal, rate, time, n=1):
        """复利计算"""
        result = principal * (1 + rate/100/n) ** (n*time)
        self.record(f"复利: 本金={principal}, 利率={rate}%, 时间={time}年, 结果={result:.2f}")
        return result
    
    def distance(self, x1, y1, x2, y2):
        """两点间距离"""
        result = math.sqrt((x2-x1)**2 + (y2-y1)**2)
        self.record(f"距离({x1},{y1})到({x2},{y2}) = {result:.2f}")
        return result
    
    def area_circle(self, radius):
        """圆的面积"""
        result = math.pi * radius ** 2
        self.record(f"圆的面积(半径={radius}) = {result:.2f}")
        return result
    
    def area_triangle(self, a, b, c):
        """三角形面积（海伦公式）"""
        s = (a + b + c) / 2
        result = math.sqrt(s * (s-a) * (s-b) * (s-c))
        self.record(f"三角形面积(边长={a},{b},{c}) = {result:.2f}")
        return result
    
    def volume_sphere(self, radius):
        """球的体积"""
        result = (4/3) * math.pi * radius ** 3
        self.record(f"球的体积(半径={radius}) = {result:.2f}")
        return result


def main():
    """主程序"""
    print("\n" + "="*50)
    print("欢迎使用科学计算器")
    print("="*50 + "\n")
    
    calc = AdvancedCalculator()
    
    # 演示基础运算
    print("=== 基础运算 ===")
    calc.add(10, 5)
    calc.subtract(10, 3)
    calc.multiply(7, 8)
    calc.divide(20, 4)
    
    # 演示高级运算
    print("\n=== 高级运算 ===")
    calc.power(2, 8)
    calc.square_root(16)
    calc.factorial(5)
    
    # 演示三角函数
    print("\n=== 三角函数 ===")
    calc.sine(math.pi / 6)  # sin(30°)
    calc.cosine(0)
    calc.tangent(math.pi / 4)  # tan(45°)
    
    # 演示对数
    print("\n=== 对数 ===")
    calc.logarithm(100, 10)
    calc.natural_log(math.e)
    
    # 演示高级功能
    print("\n=== 高级功能 ===")
    calc.gcd(48, 18)
    calc.lcm(12, 18)
    calc.percentage(25, 100)
    
    # 演示几何计算
    print("\n=== 几何计算 ===")
    calc.area_circle(5)
    calc.area_triangle(3, 4, 5)
    calc.volume_sphere(3)
    calc.distance(0, 0, 3, 4)
    
    # 演示复利计算
    print("\n=== 复利计算 ===")
    calc.compound_interest(1000, 5, 10)
    
    # 显示历史记录
    calc.show_history()
    
    # 表达式计算
    print("=== 表达式计算 ===")
    calc.evaluate_expression("(10 + 5) * 2")
    calc.evaluate_expression("2 ** 10")
    
    # 最终历史记录
    calc.show_history()


if __name__ == "__main__":
    main()
