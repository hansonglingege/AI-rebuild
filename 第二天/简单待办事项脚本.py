'''
添加待办事项（支持优先级）

标记任务完成状态

删除单个任务

清空已完成任务

多种排序方式
'''
tasks = []

#添加待办事项
def add_task():
    global tasks
    while True:
        title = input("请输入待办事项标题: ")
        priority = input("请输入待办事项优先级（高/中/低）：")
        if priority not in ["高", "中", "低"]:
            print(f"优先级输入不合法:{priority}")
            choice = input("1.请重新输入！\n2.返回主菜单!\n请输入操作选项:")
            if choice =="1":
                continue
            if choice == "2":
                break
        else:
            tasks.append({"title":title,"priority":priority,"completed":False})
            print(f"成功添加待办事项:{title}，优先级:{priority}")
            choice = input("1.继续添加待办事项！\n2.返回主菜单!\n请输入操作选项:")
            if choice == "1":
                continue
            elif choice == "2":
                break

#标记任务完成状态
def mark_completed():
    global tasks
    while True:
        title = input("请输入要标记完成的任务标题: ")
        found = False
        for task in tasks:
            if task["title"] == title:
                task["completed"] =True
                print(f"成功标记任务完成:{title}")
                found = True
                break
        if not found:
            print(f"未找到任务:{title}")
        choice = input("1.继续标记任务完成！\n2.返回主菜单!\n请输入操作选项:")
        if choice == "1":
            continue
        elif choice == "2":
            break

#删除单个任务
def del_task():
    global tasks
    while True:
        title = input("请输入要删除的任务标题: ")
        found = False
        for i,task in enumerate(tasks):
            if task["title"] == title:
                del tasks[i]
                print(f"成功删除任务:{title}")
                found = True
                break
        if not found:
            print(f"未找到任务:{title}")
        choice = input("1.继续删除任务！\n2.返回主菜单!\n请输入操作选项:")
        if choice == "1":
            continue
        elif choice == "2":
            break

#清空已完成任务
def clear_completed():
    global tasks
    tasks = [task for task in tasks if not task["completed"]]
    print("已清空所有已完成的任务！")

#多种排序方式
def sort_tasks():
    global tasks
    while True:
        print("请选择排序方式：")
        print("1.按优先级排序")
        print("2.按完成状态排序")
        print("3.按照任务名称排序")
        choice = input("请输入操作选项:")
        if choice == "1":
            tasks.sort(key=lambda x: {"高":1,"中":2,"低":3}[x["priority"]])
        elif choice == "2":
            tasks.sort(key=lambda x:{True: 1, False: 2}[x["completed"]])
        elif choice == "3":
            tasks.sort(key=lambda x:x["title"])
        else:
            print(f"输出无效:{choice}")
            choice1 = input("1.请重新输入！\n2.返回主菜单!\n请输入操作选项:")
            if choice1 == "1":
                continue
            elif choice1 == "2":
                break
        print(f"排序结果:{tasks}")
        choice = input("1.继续排序！\n2.返回主菜单!\n请输入操作选项:")
        if choice == "1":
            continue
        elif choice == "2":
            break

#菜单
def main():
    global tasks
    while True:
        print("欢迎使用待办事项管理系统！")
        print(f"当前待办事项列表:{tasks}")
        print("1.添加待办事项")
        print("2.标记任务完成状态")
        print("3.删除单个任务")
        print("4.清空已完成任务")
        print("5.多种排序方式")
        print("6.退出系统")
        choice = input("请输入操作选项：")
        if choice == "1":
            add_task()
        elif choice == "2":
            mark_completed()
        elif choice == "3":
            del_task()
        elif choice == "4":
            clear_completed()
        elif choice == "5":
            sort_tasks()
        elif choice == "6":
            print("感谢使用待办事项管理系统！")
            break
        else:
            print(f"输出无效:{choice}")
            choice1 = input("1.请重新输入！\n2.返回主菜单!\n请输入操作选项:")
            if choice1 == "1":
                continue
            elif choice1 == "2":
                break

if __name__ == "__main__":
    main()