#学生成绩统计
def input_score():
    #输入学号，姓名，语文成绩，数学成绩，英语成绩
    number = input("请输入学号:")
    name = str(input("请输入姓名:"))
    score_chinese = float(input("请输入语文成绩:"))
    score_math = float(input("请输入数学成绩:"))
    english_score = float(input("请输入英语成绩:"))
    score_list = [score_chinese,score_math,english_score]
    student_dict = {"学号":number,"姓名":name,"语文成绩":score_chinese,"数学成绩":score_math,"英语成绩":english_score}
    student_score_list = [student_dict]
    return student_score_list
def main():
    i = 0
    student_score_list = []
    while True:
        print("=======学生成绩统计系统=======")
        print("1.输入学生成绩")
        print("2.退出系统")
        choice = input("请输入选择:")
        if choice == "1":
            student_score_list.append(input_score())
            print("当前学生成绩输入成功，请核对信息：")
            print(student_score_list[i])
            i += 1
        elif choice == "2":
            print("退出系统")
            break
        else:
            print("无效选择，请重新输入")
    print("所有学生成绩统计完成，以下是输入的学生成绩信息：")
    for student in student_score_list:
        print(student)
if __name__ == "__main__":
    main()
