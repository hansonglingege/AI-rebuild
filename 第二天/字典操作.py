#字典操作
dict1 = {"name": "Alice", "age": 25, "city": "New York"}
print(f"原字典:{dict1}")
#访问字典元素
print(f"访问name键的值:{dict1['name']}")
#修改字典元素
dict1["age"] = 20
print(f"修改age键的值后字典:{dict1}")
#添加字典元素
dict1["uid"] = 12345
print(f"添加uid键后字典:{dict1}")
#删除字典元素
del dict1["city"]
print(f"删除city键后字典:{dict1}")
#遍历字典
print("遍历字典:")
for key,value in dict1.items():
    print(f"{key}:{value}")
#字典比较
dict2 = {"name": "Bob", "age": 21, "uid": 12345}
print(f"比较dict1和dict2是否相等:{dict1 == dict2}")
#字典更新
dict1.update(dict2)
print(f"更新dict1后:{dict1}")
#get方法访问字典元素
print(f"使用get方法访问name键的值:{dict1.get('name')}")
#popitem方法删除字典元素
removed_item = dict1.popitem()
print(f"使用popitem方法删除的元素:{removed_item}")