import requests

class ApiClient:
    """接口请求封装类"""
    
    def __init__(self, base_url="https://httpbin.org"):
        """
        初始化：设置基础域名和默认请求头
        """
        self.base_url = base_url
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
    
    def get(self, endpoint, params=None):
        """
        封装GET请求
        :param endpoint: 接口路径（比如 "/get"）
        :param params: 请求参数字典（比如 {"q": "三体"}）
        :return: 响应对象
        """
        url = f"{self.base_url}{endpoint}"
        print(f"[请求日志] 正在调用: {url}，参数: {params}")
        
        response = requests.get(url, params=params, headers=self.headers, timeout=5)
        
        print(f"[响应日志] 状态码: {response.status_code}")
        return response