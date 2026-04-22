#通讯录管理小脚本
contacts = []
#添加联系人
def add_contact(contacts):
    name = input("请输入联系人姓名：")
    phone = input("请输入联系人电话：")
    #校验电话号码是否合法
    if not phone.isdigit():
        print(f"电话号码不合法:{phone}")
        choice = input("1.重新输入！\n2.返回主菜单!\n请输入操作选项:")
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            main()
    else:
        contact = {"name":name,"phone":phone}
        contacts.append(contact)
        print(f"成功添加联系人:{contact}")
        choice = input("1.继续添加联系人！\n2.返回主菜单!\n请输入操作选项:")
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            main()
        return contacts

#删除联系人
def del_contact(contacts):
    if len(contacts) == 0:
        print("通讯录为空！")
        choice = input("1.添加联系人！\n2.返回主菜单!\n请输入操作选项:")
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            main()
    else:
        name = input("请输入要删除的联系人姓名：")
        found = []
        for i, contact in enumerate(contacts):
            if contact.get("name") == name:
                found.append((i, contact))
        if found:
            del contacts[found[0][0]]
            print(f"成功删除联系人:{found[0][1]['name']}")
        else:
            print(f"未找到联系人:{name}")
            choice = input("1.请重新输入！\n2.返回主菜单!\n请输入操作选项:")
            if choice == "1":
                del_contact(contacts)
            elif choice == "2":
                main()
        choice = input("1.继续删除联系人！\n2.返回主菜单!\n请输入操作选项:")
        if choice == "1":
            del_contact(contacts)
        elif choice == "2":
            main()

#查找联系人 
def find_contact(contacts):
    if len(contacts) == 0:
        print("通讯录为空！")
        choice = input("1.添加联系人！\n2.返回主菜单!\n请输入操作选项:")
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            main()
    else:
        name = input("请输入要查找的联系人姓名：")
        found = []
        for contact in contacts:
            if contact.get("name") == name:
                found.append(contact)
        if found:
                print(f"找到联系人:{found}")
                choice = input("1.继续查询联系人！\n2.返回主菜单!\n请输入操作选项:")
                if choice == "1":
                    find_contact(contacts)
                elif choice == "2":
                    main()
        else:
            print(f"未找到联系人:{name}")
            choice = input("1.请重新输入！\n2.返回主菜单!\n请输入操作选项:")
            if choice == "1":
                find_contact(contacts)
            elif choice == "2":
                main()

#修改联系人
def modify_contact(contacts):
    if len(contacts) == 0:
        print("通讯录为空！")
        choice = input("1.添加联系人！\n2.返回主菜单!\n请输入操作选项:")
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            main()
    else:
        name = input("请输入要修改的联系人姓名：")
        found = []
        for contact in contacts:
            if contact.get("name") == name:
                found.append(contact)
        if found:
                new_name = input("请输入新的联系人姓名：")
                new_phone = input("请输入新的联系人电话：")
                contacts[contacts.index(found[0])]["name"] = new_name
                contacts[contacts.index(found[0])]["phone"] = new_phone
                print(f"成功修改联系人:{found[0]}")
        else:
            print(f"未找到联系人:{name}")
            choice = input("1.请重新输入！\n2.返回主菜单!\n请输入操作选项:")
            if choice == "1":
                modify_contact(contacts)
            elif choice == "2":
                main()
        choice = input("1.继续修改联系人！\n2.返回主菜单!\n请输入操作选项:")
        if choice == "1":
            modify_contact(contacts)
        elif choice == "2":
            main()

#排序联系人
def sort_contact(contacts):
    if len(contacts) == 0:
        print("通讯录为空！")
        choice = input("1.添加联系人！\n2.返回主菜单!\n请输入操作选项:")
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            main()
    else:
        print("1.按姓名升序")
        print("2.按姓名降序")
        choice = input("请选择排序方式：")
        if choice == "1" :
            contacts.sort(key=lambda x:x["name"])
            print(f"按姓名升序排序结果:{contacts}")
        elif choice == "2":
            contacts.sort(key=lambda x:x["name"],reverse=True)
            print(f"按姓名降序排序结果:{contacts}")
        choice = input("1.继续排序联系人！\n2.返回主菜单!\n请输入操作选项:")
        if choice == "1":
            sort_contact(contacts)
        elif choice == "2":
            main()
            
def main():
    global contacts

    print("=====欢迎使用通讯录管理系统=====")
    print(f"当前联系人列表:{contacts}")
    print("1.添加联系人")
    print("2.删除联系人")
    print("3.查找联系人")
    print("4.修改联系人")
    print("5.排序联系人")
    print("6.退出系统")

    choice = input("请输入操作选项：")
    if choice == "1":
        contacts = add_contact(contacts)
    elif choice == "2":
        contacts = del_contact(contacts)
    elif choice == "3":
        find_contact(contacts)
    elif choice == "4":
        contacts = modify_contact(contacts)
    elif choice == "5":
        sort_contact(contacts)
    elif choice == "6":
        print("退出系统，感谢使用！")
        exit()

if __name__ == "__main__":
    main()