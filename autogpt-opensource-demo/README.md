# 🤖 AutoGPT 开源版 实战 Demo

基于 GitHub 知名开源项目 **[Significant-Gravitas/AutoGPT](https://github.com/Significant-Gravitas/AutoGPT)** (170k+ Stars) 的实战演示。

**4 个实用场景 · 即用配置 · 一键启动**

> 布道者出品

## 什么是 AutoGPT

AutoGPT 是 GitHub 上最知名的自主 AI Agent 框架。它能**自主完成复杂目标**：拆解任务 → 搜索互联网 → 操作文件 → 编写和执行代码 → 自我评估和修正。全程无需人类持续干预。

```
目标: "调研量子计算的最新进展并生成报告"
  │
  ▼
AutoGPT 自主执行:
  [THINK]  → [web_search]  → [THINK]  → [web_browse] →
  [THINK] → [write_to_file] → [execute_python] → [finish]
  │
  ▼
产出: workspace/quantum_research_report.md
```

## 与已有 Demo 的比较

本 Demo 与同仓库中的 `autogpt-demo`（教学框架）的关系：

| 维度 | autogpt-demo（教学框架） | autogpt-opensource-demo（本 Demo） |
|------|------------------------|----------------------------------|
| **来源** | 从零编写的约 1000 行教学代码 | 基于开源 [AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) |
| **定位** | 学习"Agent 是如何运作的" | 学习"如何在生产环境中使用 AutoGPT" |
| **运行** | 模拟模式无需 API | 需要 OpenAI API Key (clone 官方仓库) |
| **命令系统** | 4 个简化命令 | 完整的 20+ 命令 |
| **安装方式** | `pip install -r requirements.txt` | `git clone` + 配置 `.env` |
| **适用** | 教学 / 架构理解 | 实战部署 / API 调用 |

## 快速开始

```bash
cd autogpt-opensource-demo

# 1. 安装 AutoGPT（从 GitHub 克隆）
python main.py --install

# 2. 配置 API Key（编辑 AutoGPT/.env）
# OPENAI_API_KEY=sk-xxxxxxxxx

# 3. 运行案例（模拟模式，不消耗 API）
python main.py --case researcher

# 4. 真实执行（消耗 API）
python main.py --case researcher --live
```

## 四个实战案例

| # | 案例 | AutoGPT 角色 | 能力 |
|---|------|------------|------|
| 🔍 | **行业调研** | ResearchAnalyst-GPT | 搜索→整理→洞察→结构化报告 |
| 💻 | **代码开发** | FullStackDev-GPT | 需求分析→编码→测试→文档 |
| 📊 | **数据分析** | DataAnalyst-GPT | 数据生成→EDA→可视化→洞察 |
| 🎧 | **智能客服** | CustomerService-GPT | 诊断→搜索→分析→解决方案 |

## 运行方式

```bash
# 交互菜单
python main.py

# 指定案例
python main.py --case researcher      # 行业调研（模拟）
python main.py --case developer       # 代码开发（模拟）
python main.py --case analyst         # 数据分析（模拟）
python main.py --case service         # 智能客服（模拟）

# 真实执行
python main.py --case researcher --live

# 全部案例
python main.py --case all

# 直接运行案例脚本（更细粒度控制）
python cases/researcher_case.py --topic "量子计算" --list
python cases/researcher_case.py --topic "AI Agent" --live
```

## 项目结构

```
autogpt-opensource-demo/
├── main.py                          # 🚀 主启动器（安装/案例/交互）
├── README.md
├── configs/                         # ⚙️ 即用配置
│   ├── default.env                  #   .env 配置模板
│   ├── ai_settings_researcher.yml   #   调研分析师
│   ├── ai_settings_developer.yml    #   开发工程师
│   ├── ai_settings_analyst.yml      #   数据分析师
│   └── ai_settings_customer_service.yml  # 智能客服
├── cases/                           # 📋 案例脚本
│   ├── researcher_case.py           #   案例 1: 行业调研
│   ├── developer_case.py            #   案例 2: 代码开发
│   ├── analyst_case.py              #   案例 3: 数据分析
│   └── customer_service_case.py     #   案例 4: 智能客服
├── scripts/                         # 🔧 安装脚本
│   ├── install.sh                   #   Linux/macOS
│   └── install.bat                  #   Windows
├── tests/
│   └── test_bootstrap.py            # 🧪 配置验证测试
└── docs/
    ├── 部署文档.md                   # 安装部署指南
    ├── 使用指南.md                   # 运行模式与最佳实践
    ├── 配置详解.md                   # .env + AI Settings 详解
    └── 案例说明.md                   # 4 个案例的完整执行流程
```

## 前置要求

| 项目 | 要求 |
|------|------|
| Python | 3.10 - 3.12 |
| Git | 2.30+ |
| OpenAI API Key | 已充值的 API 账户 |
| Docker | 可选（推荐用于安全代码执行） |

## 测试

```bash
pip install pytest pyyaml
pytest tests/ -v
```

## 文档

| 文档 | 内容 |
|------|------|
| [部署文档](docs/部署文档.md) | 安装部署步骤、环境配置、故障排查 |
| [使用指南](docs/使用指南.md) | 运行模式、4 个案例、最佳实践、费用参考 |
| [配置详解](docs/配置详解.md) | .env 详解、AI Settings 编写、模型选择建议 |
| [案例说明](docs/案例说明.md) | 每个案例的详细执行流程和产出文件 |

## 许可

- 本 Demo 的配置和脚本：仅供学习、研究和交流目的使用
- AutoGPT 本身：[MIT License](https://github.com/Significant-Gravitas/AutoGPT/blob/master/LICENSE)
