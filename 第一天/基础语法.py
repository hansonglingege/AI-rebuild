### 变量
name = "Alice"
age = 30
height = 1.65
### 字符串
greeting = "Hello, " + name + "!"
print(greeting)
### 数字
sum = age + 5
print("Age in 5 yars:", sum)
### 列表
fruits = ["apple","banana","orange"]
print("First fruit:",fruits[0])
print("Second fruit:",fruits[1])
print("Number of  fruits:",len(fruits))
### 字典
person = {"name":"Alice","age":30,"height":1.65}
print("Name:",person["name"])
print("Age:",person["age"])
print("Height:",person["height"])
### 条件语句
if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")
### 循环
for fruit in fruits:
    print("I like",fruits)
### 函数
def greet(name):
    return "Hello," + name + "!"
print(greet("Bob"))