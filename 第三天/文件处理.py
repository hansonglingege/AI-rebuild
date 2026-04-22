import csv
import json
import mysql.connector

#写文本文件
file_path = "D:\\研究生\\学习方案\\Python学习\\第一天\\词频.txt"
file = open(file_path,'w',encoding='utf-8')
try:
    file_content = file.write("Hello, World!")
    print(file_content)
finally:
    file.close()
#读文本文件
with open(file_path,'r',encoding='utf-8') as file:
    content = file.read()
    print(content)

#写csv文件
csv_file_path = "D:\\研究生\\学习方案\\Python学习\\第一天\\词频.csv"
data = [["单词","频率"],["Python",100],["编程",80],["学习",60]]
with open(csv_file_path,'w',newline='',encoding='utf-8') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerows(data)
#读csv文件
with open(csv_file_path,'r',encoding='utf-8') as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        print(row)
#写入json文件
json_file_path = "D:\\研究生\\学习方案\\Python学习\\第一天\\词频.json"
data = {"单词":"Python","频率":100}
with open(json_file_path,'w',encoding='utf-8') as jsonfile:
    json.dump(data,jsonfile,ensure_ascii=False,indent=4)
#读取json文件
with open(json_file_path,'r',encoding='utf-8') as jsonfile:
    data = json.load(jsonfile)
    print(data)

#写入mysql数据库
print("连接数据库...")
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="testdb"
)
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS word_freq(word VARCHAR(255), freq INT)")
cursor.execute("INSERT INTO word_freq(word,freq) VALUES(%s,%s)",("Python",100))
conn.commit()
print("数据插入成功！")
cursor.execute("show databases")
databases = cursor.fetchall()
print("数据库列表:")
for db in databases:
    print(db)
conn.close()