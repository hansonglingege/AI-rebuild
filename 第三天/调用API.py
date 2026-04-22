"""
调用一个公用API
给请求加异常处理和日志打印
"""
import requests
import logging
logging.basicConfig(level=logging.INFO,format='%(asctime)s - %(levelname)s - %(message)s')

def get_api(url):
    try:
        response = requests.get(url)
        response.raise_for_status()  # 如果响应状态码不是200，会抛出HTTPError异常
        logging.info(f"请求成功: {response.status_code}")
        return response.json()  # 返回JSON格式的数据
    except requests.exceptions.HTTPError as http_err:
        logging.error(f"HTTP错误: {http_err}")
    except requests.exceptions.ConnectionError as conn_err:
        logging.error(f"连接错误: {conn_err}")
    except requests.exceptions.Timeout as timeout_err:
        logging.error(f"请求超时: {timeout_err}")
    except requests.exceptions.RequestException as req_err:
        logging.error(f"请求异常: {req_err}")
#调用API
api_url = "https://jsonplaceholder.typicode.com/posts/1"
data = get_api(api_url)
if data:
    logging.info(f"API返回数据: {data}")
else:
    print("无返回值")