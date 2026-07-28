#import requests
#
## 1. 这是我们要调用的测试专用接口
#url = "https://httpbin.org/get"
#params = {"search_word": "三体", "page": 1}
#
## 2. 顺手加个请求头
#headers = {
#    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
#}
#
## 3. 发送GET请求
#response = requests.get(url, params=params, headers=headers)
#
## 4. 打印结果
#print("=================== 执行结果 ===================")
#print("状态码:", response.status_code)
#
## 把返回的JSON转为字典，专门把“参数回显”部分打印出来
#result_json = response.json()
#print("服务器回显的参数:", result_json.get("args"))
#
## 简单判断一下
#if response.status_code == 200:
#    print("✅ 恭喜！自动化请求完全跑通！")
#else:
#    print("❌ 出了点小状况，检查一下网络或代码")