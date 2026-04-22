#列表推导式
name = ["alice", "bob", "charlie", "dave", "eve"]
new_name = [n.upper() for n in name if len(n) > 3] 
print(f"新的列表:{new_name}")
#生成器表达式
squares = (x**2 for x in range(10))
print(f"生成器表达式结果:{squares}")
print(f"生成器表达式的值:{list(squares)}")
#字典推导式
numbers = {x: x**2 for x in range(5)}
print(f"字典推导式结果:{numbers}")
list1 = ["apple", "banana", "cherry"]
dict1 = {key: len(key) for key in list1}
print(f"字典推导式结果:{dict1}")
#元组推导式
tuple1 = tuple(x**2 for x in range(5))
print(f"元组推导式结果:{tuple1}")