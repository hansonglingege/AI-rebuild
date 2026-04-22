import time
#图书管理类
class BookManager:
    def __init__(self):
        self.books = []
    def add_book(self, book):
        self.books.append(book)
    def remove_book(self, book):
        if book in self.books:
            self.books.remove(book)
    def list_books(self):
        return self.books
#用户对象类
class User:
    def __init__(self, name):
        self.name = name
        self.id = id
        self.borrowed_books = []
        self.borrowed_books_count = 0
        self.borrow_book_time = None
    def borrow_book(self, book):
        if book in self.borrowed_books:
            print(f"{self.name}已经借阅了{book}")
        else:
            self.borrowed_books.append(book)
            self.borrowed_books_count += 1
            self.borrow_book_time = time.time()
            print(f"在{time.ctime(self.borrow_book_time)}, {self.name}成功借阅了{book}")
#创建图书管理对象
manager = BookManager()
#添加图书
manager.add_book("Python编程从入门到实践")
manager.add_book("数据科学入门")
manager.add_book("机器学习实战")
manager.add_book("深度学习入门")
#列出图书
print("图书列表:")
for book in manager.list_books():
    print(book)
print("\n")
#删除图书
manager.remove_book("数据科学入门")
#列出图书
print("更新后的图书列表:")
for book in manager.list_books():
    print(book)
print("\n")

#创建用户对象
user1 = User("Alice")
user2 = User("Bob")
#用户借阅图书
user1.borrow_book("Python编程从入门到实践")
user2.borrow_book("机器学习实战")
user1.borrow_book("Python编程从入门到实践")
