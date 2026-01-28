# ============================================
# Python 实战项目1：待办事项管理系统
# ============================================

import json
import os
from datetime import datetime

class TodoItem:
    """待办事项类"""
    def __init__(self, title, description="", priority="中", due_date=""):
        self.title = title
        self.description = description
        self.priority = priority  # 低、中、高
        self.due_date = due_date
        self.completed = False
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def mark_completed(self):
        self.completed = True
    
    def mark_incomplete(self):
        self.completed = False
    
    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "due_date": self.due_date,
            "completed": self.completed,
            "created_at": self.created_at
        }
    
    def __str__(self):
        status = "✓" if self.completed else "○"
        return f"{status} [{self.priority}] {self.title} (截止: {self.due_date})"


class TodoManager:
    """待办事项管理器"""
    def __init__(self, filename="todos.json"):
        self.filename = filename
        self.todos = []
        self.load_todos()
    
    def load_todos(self):
        """从文件加载待办事项"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    for item in data:
                        todo = TodoItem(
                            item["title"],
                            item.get("description", ""),
                            item.get("priority", "中"),
                            item.get("due_date", "")
                        )
                        todo.completed = item.get("completed", False)
                        todo.created_at = item.get("created_at", "")
                        self.todos.append(todo)
                print(f"已加载 {len(self.todos)} 个待办事项")
            except Exception as e:
                print(f"加载文件出错: {e}")
    
    def save_todos(self):
        """保存待办事项到文件"""
        try:
            with open(self.filename, "w", encoding="utf-8") as f:
                data = [todo.to_dict() for todo in self.todos]
                json.dump(data, f, ensure_ascii=False, indent=2)
            print("待办事项已保存")
        except Exception as e:
            print(f"保存文件出错: {e}")
    
    def add_todo(self, title, description="", priority="中", due_date=""):
        """添加待办事项"""
        todo = TodoItem(title, description, priority, due_date)
        self.todos.append(todo)
        print(f"已添加: {title}")
        self.save_todos()
    
    def remove_todo(self, index):
        """删除待办事项"""
        if 0 <= index < len(self.todos):
            removed = self.todos.pop(index)
            print(f"已删除: {removed.title}")
            self.save_todos()
        else:
            print("索引无效")
    
    def mark_completed(self, index):
        """标记为完成"""
        if 0 <= index < len(self.todos):
            self.todos[index].mark_completed()
            print(f"已完成: {self.todos[index].title}")
            self.save_todos()
        else:
            print("索引无效")
    
    def mark_incomplete(self, index):
        """标记为未完成"""
        if 0 <= index < len(self.todos):
            self.todos[index].mark_incomplete()
            print(f"已标记为未完成: {self.todos[index].title}")
            self.save_todos()
        else:
            print("索引无效")
    
    def list_todos(self, filter_by=None):
        """列出待办事项"""
        if not self.todos:
            print("没有待办事项")
            return
        
        print("\n" + "="*60)
        print("待办事项列表")
        print("="*60)
        
        for i, todo in enumerate(self.todos):
            if filter_by == "completed" and not todo.completed:
                continue
            if filter_by == "incomplete" and todo.completed:
                continue
            print(f"{i}. {todo}")
        print("="*60 + "\n")
    
    def search_todos(self, keyword):
        """搜索待办事项"""
        results = []
        for i, todo in enumerate(self.todos):
            if keyword.lower() in todo.title.lower() or keyword.lower() in todo.description.lower():
                results.append((i, todo))
        
        if results:
            print(f"\n搜索结果 (共 {len(results)} 项):")
            for i, todo in results:
                print(f"{i}. {todo}")
        else:
            print("未找到匹配的待办事项")
    
    def get_statistics(self):
        """获取统计信息"""
        total = len(self.todos)
        completed = sum(1 for todo in self.todos if todo.completed)
        incomplete = total - completed
        
        print("\n" + "="*40)
        print("统计信息")
        print("="*40)
        print(f"总数: {total}")
        print(f"已完成: {completed}")
        print(f"未完成: {incomplete}")
        if total > 0:
            print(f"完成率: {completed/total*100:.1f}%")
        print("="*40 + "\n")


def main():
    """主程序"""
    manager = TodoManager()
    
    # 演示功能
    print("\n=== 待办事项管理系统演示 ===\n")
    
    # 添加一些示例待办事项
    manager.add_todo("学习Python基础", "掌握变量、数据类型、控制流", "高", "2024-02-15")
    manager.add_todo("完成项目", "完成待办事项管理系统", "高", "2024-02-20")
    manager.add_todo("阅读书籍", "阅读《Python编程》", "中", "2024-02-28")
    manager.add_todo("健身", "每周三次健身房", "低", "2024-03-01")
    
    # 列出所有待办事项
    manager.list_todos()
    
    # 标记第一个为完成
    manager.mark_completed(0)
    
    # 列出未完成的待办事项
    print("未完成的待办事项:")
    manager.list_todos(filter_by="incomplete")
    
    # 搜索
    print("搜索 'Python':")
    manager.search_todos("Python")
    
    # 获取统计信息
    manager.get_statistics()
    
    # 删除一个待办事项
    manager.remove_todo(3)
    
    # 最终列表
    print("最终待办事项列表:")
    manager.list_todos()
    
    # 最终统计
    manager.get_statistics()


if __name__ == "__main__":
    main()
