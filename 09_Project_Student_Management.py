# ============================================
# Python 实战项目3：学生管理系统
# ============================================

import json
import os
from datetime import datetime

class Student:
    """学生类"""
    def __init__(self, student_id, name, age, grade, email=""):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.grade = grade
        self.email = email
        self.courses = {}  # 课程名: 成绩
        self.enrollment_date = datetime.now().strftime("%Y-%m-%d")
    
    def add_course(self, course_name, score):
        """添加课程成绩"""
        if 0 <= score <= 100:
            self.courses[course_name] = score
            return True
        return False
    
    def remove_course(self, course_name):
        """删除课程"""
        if course_name in self.courses:
            del self.courses[course_name]
            return True
        return False
    
    def get_average_score(self):
        """获取平均成绩"""
        if not self.courses:
            return 0
        return sum(self.courses.values()) / len(self.courses)
    
    def get_grade_level(self):
        """获取成绩等级"""
        avg = self.get_average_score()
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 60:
            return "D"
        else:
            return "F"
    
    def to_dict(self):
        """转换为字典"""
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "grade": self.grade,
            "email": self.email,
            "courses": self.courses,
            "enrollment_date": self.enrollment_date
        }
    
    def __str__(self):
        avg = self.get_average_score()
        return f"ID: {self.student_id} | 姓名: {self.name} | 年级: {self.grade} | 平均成绩: {avg:.2f}"


class StudentManagementSystem:
    """学生管理系统"""
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = {}
        self.load_students()
    
    def load_students(self):
        """加载学生数据"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    for student_data in data:
                        student = Student(
                            student_data["student_id"],
                            student_data["name"],
                            student_data["age"],
                            student_data["grade"],
                            student_data.get("email", "")
                        )
                        student.courses = student_data.get("courses", {})
                        student.enrollment_date = student_data.get("enrollment_date", "")
                        self.students[student.student_id] = student
                print(f"已加载 {len(self.students)} 个学生")
            except Exception as e:
                print(f"加载文件出错: {e}")
    
    def save_students(self):
        """保存学生数据"""
        try:
            with open(self.filename, "w", encoding="utf-8") as f:
                data = [student.to_dict() for student in self.students.values()]
                json.dump(data, f, ensure_ascii=False, indent=2)
            print("学生数据已保存")
        except Exception as e:
            print(f"保存文件出错: {e}")
    
    def add_student(self, student_id, name, age, grade, email=""):
        """添加学生"""
        if student_id in self.students:
            print(f"学生ID {student_id} 已存在")
            return False
        
        student = Student(student_id, name, age, grade, email)
        self.students[student_id] = student
        print(f"已添加学生: {name}")
        self.save_students()
        return True
    
    def remove_student(self, student_id):
        """删除学生"""
        if student_id in self.students:
            name = self.students[student_id].name
            del self.students[student_id]
            print(f"已删除学生: {name}")
            self.save_students()
            return True
        else:
            print(f"学生ID {student_id} 不存在")
            return False
    
    def get_student(self, student_id):
        """获取学生信息"""
        return self.students.get(student_id)
    
    def add_course_score(self, student_id, course_name, score):
        """添加课程成绩"""
        student = self.get_student(student_id)
        if student:
            if student.add_course(course_name, score):
                print(f"已为 {student.name} 添加课程 {course_name}，成绩: {score}")
                self.save_students()
                return True
            else:
                print("成绩必须在0-100之间")
                return False
        else:
            print(f"学生ID {student_id} 不存在")
            return False
    
    def list_all_students(self):
        """列出所有学生"""
        if not self.students:
            print("没有学生信息")
            return
        
        print("\n" + "="*80)
        print("学生列表")
        print("="*80)
        for student in self.students.values():
            print(student)
        print("="*80 + "\n")
    
    def search_student(self, keyword):
        """搜索学生"""
        results = []
        for student in self.students.values():
            if keyword.lower() in student.name.lower() or keyword in student.student_id:
                results.append(student)
        
        if results:
            print(f"\n搜索结果 (共 {len(results)} 个):")
            for student in results:
                print(student)
        else:
            print("未找到匹配的学生")
    
    def get_top_students(self, n=5):
        """获取成绩最好的学生"""
        sorted_students = sorted(
            self.students.values(),
            key=lambda s: s.get_average_score(),
            reverse=True
        )
        
        print(f"\n成绩最好的 {min(n, len(sorted_students))} 个学生:")
        for i, student in enumerate(sorted_students[:n], 1):
            print(f"{i}. {student.name} - 平均成绩: {student.get_average_score():.2f}")
    
    def get_students_by_grade(self, grade):
        """按年级获取学生"""
        results = [s for s in self.students.values() if s.grade == grade]
        
        if results:
            print(f"\n{grade} 的学生 (共 {len(results)} 个):")
            for student in results:
                print(student)
        else:
            print(f"没有 {grade} 的学生")
    
    def get_statistics(self):
        """获取统计信息"""
        if not self.students:
            print("没有学生数据")
            return
        
        total = len(self.students)
        avg_age = sum(s.age for s in self.students.values()) / total
        avg_score = sum(s.get_average_score() for s in self.students.values()) / total
        
        print("\n" + "="*50)
        print("统计信息")
        print("="*50)
        print(f"总学生数: {total}")
        print(f"平均年龄: {avg_age:.1f}")
        print(f"平均成绩: {avg_score:.2f}")
        
        # 按年级统计
        grades = {}
        for student in self.students.values():
            if student.grade not in grades:
                grades[student.grade] = 0
            grades[student.grade] += 1
        
        print("\n按年级统计:")
        for grade, count in sorted(grades.items()):
            print(f"  {grade}: {count}人")
        print("="*50 + "\n")
    
    def show_student_details(self, student_id):
        """显示学生详细信息"""
        student = self.get_student(student_id)
        if not student:
            print(f"学生ID {student_id} 不存在")
            return
        
        print("\n" + "="*60)
        print(f"学生详细信息 - {student.name}")
        print("="*60)
        print(f"学号: {student.student_id}")
        print(f"年龄: {student.age}")
        print(f"年级: {student.grade}")
        print(f"邮箱: {student.email}")
        print(f"入学日期: {student.enrollment_date}")
        print(f"\n课程成绩:")
        if student.courses:
            for course, score in student.courses.items():
                print(f"  {course}: {score}")
            print(f"\n平均成绩: {student.get_average_score():.2f}")
            print(f"成绩等级: {student.get_grade_level()}")
        else:
            print("  暂无课程成绩")
        print("="*60 + "\n")


def main():
    """主程序"""
    print("\n" + "="*60)
    print("欢迎使用学生管理系统")
    print("="*60 + "\n")
    
    system = StudentManagementSystem()
    
    # 添加学生
    print("=== 添加学生 ===")
    system.add_student("2024001", "张三", 18, "高一", "zhangsan@email.com")
    system.add_student("2024002", "李四", 18, "高一", "lisi@email.com")
    system.add_student("2024003", "王五", 19, "高二", "wangwu@email.com")
    system.add_student("2024004", "赵六", 19, "高二", "zhaoliu@email.com")
    system.add_student("2024005", "孙七", 20, "高三", "sunqi@email.com")
    
    # 添加课程成绩
    print("\n=== 添加课程成绩 ===")
    system.add_course_score("2024001", "数学", 85)
    system.add_course_score("2024001", "英语", 90)
    system.add_course_score("2024001", "物理", 88)
    
    system.add_course_score("2024002", "数学", 92)
    system.add_course_score("2024002", "英语", 88)
    system.add_course_score("2024002", "物理", 95)
    
    system.add_course_score("2024003", "数学", 78)
    system.add_course_score("2024003", "英语", 82)
    system.add_course_score("2024003", "物理", 80)
    
    # 列出所有学生
    system.list_all_students()
    
    # 显示学生详细信息
    print("=== 学生详细信息 ===")
    system.show_student_details("2024001")
    system.show_student_details("2024002")
    
    # 搜索学生
    print("=== 搜索学生 ===")
    system.search_student("张")
    
    # 按年级获取学生
    print("\n=== 按年级获取学生 ===")
    system.get_students_by_grade("高一")
    
    # 获取成绩最好的学生
    print("\n=== 成绩最好的学生 ===")
    system.get_top_students(3)
    
    # 统计信息
    system.get_statistics()


if __name__ == "__main__":
    main()
