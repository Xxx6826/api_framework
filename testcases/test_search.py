import sys
import os
# 把项目根目录加入系统路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
import allure
from api_client import ApiClient
from utils.yaml_loader import load_yaml
from config.settings import BASE_URL

# 1. 添加装饰器：feature 代表模块名
@allure.feature("搜索模块")
class TestSearch:

    # 2. 添加装饰器：story 代表子功能
    @allure.story("关键词搜索")
    @pytest.mark.parametrize("case_data", load_yaml("search_data.yaml"))
    def test_search(self, case_data):
        # 3. 添加 step（步骤），让报告里看得更清晰
        with allure.step(f"执行用例: {case_data.get('name')}"):
            client = ApiClient(base_url=BASE_URL)
            params = case_data.get("params")
            expected = case_data.get("expected_keyword")

            # 4. 【核心亮点】把请求参数挂载到报告里（面试官最看重的点）
            allure.attach(str(params), name="请求参数", attachment_type=allure.attachment_type.TEXT)

            response = client.get("/get", params=params)

            # 5. 【核心亮点】把服务器返回的原始数据也挂到报告里
            allure.attach(response.text[:500], name="响应体", attachment_type=allure.attachment_type.TEXT)

            # 6. 断言
            assert response.status_code == 200
            if expected:
                result_json = response.json()
                assert result_json.get("args", {}).get("q") == expected

            # 7. 这个打印内容会出现在终端
            print(f"✅ 用例 '{case_data.get('name')}' 执行通过！")