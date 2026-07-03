"""
案例 2: 代码开发 —— 使用 AutoGPT 开发者角色
布道者

目标: 根据需求描述，AutoGPT 自主完成编码、测试、文档全流程

对应的 AI Settings: configs/ai_settings_developer.yml

AutoGPT 将自主:
    1. 分析需求，规划项目结构
    2. 逐个编写代码文件
    3. 编写并运行测试
    4. 生成文档

用法:
    python cases/developer_case.py --task "构建一个 RESTful API 服务"
    python cases/developer_case.py --task "..." --live
"""
import os
import sys
import argparse

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

PRESET_TASKS = {
    "CLI 工具": (
        "用 Python 开发一个 CLI 工具 cli-progress，用于显示文件处理进度条。\n"
        "功能: 支持单文件/多文件进度；支持彩色输出；可自定义进度条样式（条状/百分比/旋转）；\n"
        "      支持估计剩余时间；支持子任务嵌套进度。\n"
        "项目结构: cli_progress/main.py, cli_progress/progress.py, cli_progress/__init__.py, "
        "README.md, tests/test_progress.py\n"
        "要求: 使用 typing 类型标注，每个函数有 docstring，编写单元测试"
    ),
    "API 服务": (
        "用 Python FastAPI 构建一个 RESTful 书签管理 API 服务。\n"
        "功能: 用户注册/登录 (JWT)；书签 CRUD；按标签分类和搜索；导入/导出 JSON 格式；\n"
        "      支持分页；请求频率限制。\n"
        "项目结构: main.py, models.py, schemas.py, auth.py, routers/bookmarks.py, "
        "routers/users.py, database.py, config.py, README.md, tests/\n"
        "要求: 完整的 FastAPI 项目，包含 OpenAPI 文档和单元测试"
    ),
    "网页爬虫": (
        "用 Python 开发一个新闻聚合爬虫 news-crawler。\n"
        "功能: 支持多源 RSS/Atom 订阅解析；可配置爬取频率和深度；\n"
        "      HTML 正文提取（readability 算法）；数据存储 SQLite/JSON；\n"
        "      关键词过滤和去重（SimHash）。\n"
        "项目结构: crawler/main.py, crawler/rss.py, crawler/extractor.py, "
        "crawler/dedup.py, crawler/storage.py, config.yaml, README.md\n"
        "要求: 使用 asyncio 异步爬取，有完善的错误处理和重试机制"
    ),
}

AUTOGPT_DIR = "AutoGPT"
AI_SETTINGS = "configs/ai_settings_developer.yml"


def run_developer_case(task_key: str = None, custom_task: str = None, live: bool = False):
    if task_key and task_key in PRESET_TASKS:
        goal = PRESET_TASKS[task_key]
        print(f"\n💻 开发任务: {task_key}")
    elif custom_task:
        goal = custom_task
        print(f"\n💻 自定义开发任务")
    else:
        task_key = list(PRESET_TASKS.keys())[0]
        goal = PRESET_TASKS[task_key]
        print(f"\n💻 默认开发任务: {task_key}")

    print(f"   AI 角色: FullStackDev-GPT (全栈开发工程师)")

    ai_settings_path = os.path.join("..", AI_SETTINGS)
    cmd = [
        sys.executable, "-m", "autogpt",
        "--ai-settings", ai_settings_path,
        "--goal", goal,
    ]

    if live:
        print("🚀 启动 AutoGPT（真实执行模式）...")
        import subprocess
        cd_dir = os.path.join(os.path.dirname(__file__), "..", AUTOGPT_DIR)
        if os.path.isdir(cd_dir):
            subprocess.run(cmd, cwd=cd_dir)
        else:
            print(f"\n❌ 未找到 AutoGPT 目录: {cd_dir}")
            print(f"   请先运行: bash scripts/install.sh")
    else:
        print("\n🟡 模拟模式 —— 展示执行计划")
        print(f"{'─' * 60}")
        print(f"\n等效命令:")
        print(f"  cd AutoGPT")
        print(f"  source .venv/bin/activate")
        print(f"  {' '.join(cmd)}")
        print(f"\nAutoGPT 将自主执行以下步骤:")
        print(f"  1. [THINK] 分析需求，规划项目文件结构")
        print(f"  2. [write_to_file] 创建项目文件（setup.py / pyproject.toml）")
        print(f"  3. [write_to_file] 逐个编写核心代码模块")
        print(f"  4. [write_to_file] 编写单元测试代码")
        print(f"  5. [execute_python_file] 运行测试验证")
        print(f"  6. [THINK] 如有失败，分析错误并修复 → 回到步骤 3-5")
        print(f"  7. [write_to_file] 生成 README.md 和 API 文档")
        print(f"  8. [finish] 任务完成，提交交付物")
        print(f"\n预计 Token 消耗: ~0.5-1.0 USD (GPT-4o)")
        print(f"预计执行时间: 5-15 分钟")
        print(f"{'─' * 60}")

        print(f"\n📁 预期产出文件结构:")
        print(f"  workspace/")
        print(f"  ├── main.py / cli.py")
        print(f"  ├── core.py / models.py")
        print(f"  ├── tests/")
        print(f"  │   └── test_*.py")
        print(f"  └── README.md")
        print(f"\n💡 提示: 添加 --live 参数可实际运行 AutoGPT")


def main():
    parser = argparse.ArgumentParser(description="AutoGPT 开源版 - 代码开发案例")
    parser.add_argument("--task", type=str, choices=list(PRESET_TASKS.keys()), help="选择预置开发任务")
    parser.add_argument("--custom", type=str, help="自定义开发任务")
    parser.add_argument("--live", action="store_true", help="实际运行 AutoGPT")
    parser.add_argument("--list", action="store_true", help="列出所有预置任务")

    args = parser.parse_args()

    if args.list:
        print("\n可用的预置开发任务:")
        for i, (key, desc) in enumerate(PRESET_TASKS.items(), 1):
            print(f"\n  {i}. {key}")
            print(f"     {desc[:200]}...")
        return

    run_developer_case(task_key=args.task, custom_task=args.custom, live=args.live)


if __name__ == "__main__":
    main()
