#不可更改对象string、tuple、numbers
def change(a):
    a = 10
    print(a)

#可更改对象list、dict、set
def change_list(b):
    b.append(4)
    print(b)

#不定长参数
def sum_all(*args):
    total = ''
    for str in args:
        total = total + str
    return total
def demo_kwargs(**kwargs):
        for key, value in kwargs.items():
            print(f"{key}: {value}")

#递归 - 计算数字累加
def recursive_sum(n):
    if n == 0:
        return 0
    else:
        return n + recursive_sum(n-1)

if __name__ == "__main__":
    a = 5
    change(a)
    print(f"a = {a}\n")

    b = [1,2,3]
    print(f"原列表:{b}")
    change_list(b)
    print(f"修改后列表:{b}\n")

    result = sum_all("1","2","3","4","5","x")
    print(f"不定长参数求和结果:{result}\n")

    demo_kwargs(name="Alice", age=25, city="New York")
    print()

    num = 5
    result = recursive_sum(num)
    print(f"{num}的累加结果:{result}\n")