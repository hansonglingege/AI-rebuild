#读取一个csv文件并清洗数据，去除空行和重复行，并将清洗后的数据写入json文件
import csv 
import json
csv_file_path = "第三天\\词频.csv"
json_file_path = "第三天\\词频_cleaned.json"
#读取csv文件并清洗数据
cleaned_data = []
with open(csv_file_path,'r',encoding='utf-8') as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        if row and row not in cleaned_data:
            cleaned_data.append(row)
#将清洗后的数据写入json文件
with open(json_file_path,'w',encoding='utf-8') as jsonfile:
    json.dump(cleaned_data,jsonfile,ensure_ascii=False,indent=4)
