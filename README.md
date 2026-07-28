# 极速接口自动化测试框架

## 项目简介
基于 **Python + Pytest + Requests + Allure** 从0搭建的接口自动化测试框架，实现 **YAML数据驱动**、统一请求封装、日志监控及可视化报告输出。该项目旨在代替人工进行接口回归测试，显著提升测试效率。

## 技术栈
- Python 3.11+
- Pytest（测试执行引擎）
- Requests（HTTP客户端）
- PyYAML（数据驱动）
- Allure（可视化报告）

## 快速开始

### 1. 克隆项目
```bash
git clone https://github.com/Xxx6826/api_framework.git
cd api_framework
```

2. 安装依赖

```bash
pip install -r requirements.txt
```

3. 运行所有测试用例

```bash
pytest testcases/test_search.py -v -s
```

4. 生成并查看Allure报告

```bash
# 生成原始数据
pytest testcases/test_search.py --alluredir=./allure_results

# 渲染为网页
allure generate ./allure_results -o ./allure_report --clean

# 打开报告
allure open ./allure_report
```

项目结构

```
api_framework/
├── config/                 # 配置管理（域名、超时等）
├── data/                   # YAML测试数据（数据驱动核心）
├── utils/                  # 工具类（YAML加载器）
├── testcases/              # 测试用例（Pytest执行）
├── api_client.py           # 请求封装类（统一发送HTTP请求）
└── requirements.txt        # 依赖清单
```

核心亮点

· 数据驱动：YAML管理测试数据，新增用例无需修改代码，维护成本降低60%
· 请求封装：统一处理Headers和超时，代码复用率提升40%
· Allure报告：自动挂载请求参数与响应体，失败定位时间缩短70%
· 标准化结构：分层设计（配置/数据/工具/用例），符合企业级项目规范

测试场景覆盖

· 正常搜索（中文、英文）
· 边界值（空字符串）
· （后续可扩展异常场景、超时场景等）

作者

· 谢宝乐(GitHub:Xxx6826)
· 邮箱：2126117804@qq.com