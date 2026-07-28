import yaml
import os

def load_yaml(file_name):
    """
    读取 data 目录下的 YAML 文件
    :param file_name: 文件名（比如 "search_data.yaml"）
    :return: 解析后的数据（字典或列表）
    """
    # 获取项目根目录的绝对路径
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    # 拼接出 data 文件夹的完整路径
    file_path = os.path.join(base_dir, 'data', file_name)
    
    with open(file_path, 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f)
    return data.get("test_cases", [])  # 取出 test_cases 这个列表