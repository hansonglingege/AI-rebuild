#try/except
try:
    print(5/10)
except ZeroDivisionError as e:
    print(f"发生错误:{e}")
#try/finally
file_path = "D:\\研究生\\学习方案\\Python学习\\第一天\\词频.txt"
file = open(file_path,'w',encoding='utf-8')
try:
    file_content = file.write("Hello, World!")
    print(file_content)
except Exception as e:
    print(f"发生错误:{e}")
finally:
    file.close()