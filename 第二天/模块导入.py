#模块导入
from math import *
import math
import random
import time
import os
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def main():
    print(f"math模块的计算结果:{math.sqrt(16)}")
    print(f"random模块生成的随机数：{random.randint(1,10)}")
    print(f"随机数random.random()生成的随机数：{random.random()}")
    print(f"当前时间戳:{time.time()}")

if __name__ == "__main__":
    main()

#动态导入模块
module_name = input("请输入你需要导入的模块名称:")
try:
    module = __import__(module_name)
    print(f"成功导入模块:{module_name}")    
except ImportError:
    print(f"导入模块失败:{module_name}")
