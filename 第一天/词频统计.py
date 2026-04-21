#词频统计
def word_count(re_txt):
    with open(re_txt,'r',encoding='utf-8') as f:
        txt = f.read()
        #print(f"文本内容:\n{txt}")
        for ch in '''!"$%&()*+,-./;:<=>?@[\\]^_{|}~''\n\t ''':
            txt = txt.replace(ch,' ')
        #print(f"文本内容去除标点符号:\n{txt}")
        words = txt.split()
        #print(f"文本内容分词结果:\n{words}")
        counts = {}
        for word in words:
            counts[word] = counts.get(word,0) +1
    return counts

if __name__ == "__main__":
    load_txt = input("请输入你需要统计词频的文本路径:").strip().strip('"').strip("'")
    print(f"{load_txt}")
    result = word_count(load_txt)
    print(f"词频统计结果:\n{result}")