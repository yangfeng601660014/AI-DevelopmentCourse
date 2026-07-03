"""
案例 4: 智能客服 —— 使用 AutoGPT 客服 Agent 角色
布道者

目标: 模拟一个 SaaS 产品的技术支持 Agent，诊断并解决用户问题

对应的 AI Settings: configs/ai_settings_customer_service.yml

AutoGPT 将自主:
    1. 理解用户问题
    2. 搜索文档和社区解决方案
    3. 解析错误日志（如有）
    4. 提供分步骤的解决方案

用法:
    python cases/customer_service_case.py
    python cases/customer_service_case.py --live
"""
import os
import sys
import argparse

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 模拟用户问题
SUPPORT_SCENARIOS = {
    "API 报错": (
        "一位用户在使用我们的 REST API 时遇到了 500 Internal Server Error。\n"
        "错误日志如下:\n"
        "```\n"
        "Traceback (most recent call last):\n"
        "  File '/app/api/handlers.py', line 142, in create_order\n"
        "    result = await db.execute(query, params)\n"
        "  File '/app/db/connection.py', line 89, in execute\n"
        "    raise DatabaseConnectionError('Connection pool exhausted')\n"
        "DatabaseConnectionError: Connection pool exhausted\n"
        "```\n"
        "请诊断这个问题的根因，并提供解决方案。"
    ),
    "性能问题": (
        "用户反映我们的 Web 应用在高峰时段（每天 14:00-16:00）响应缓慢，\n"
        "页面加载时间从正常 200ms 飙升到 3-5 秒。\n"
        "技术栈: Python FastAPI + PostgreSQL + Redis + Nginx\n"
        "请分析可能的原因并给出排查和优化建议。"
    ),
    "部署问题": (
        "用户尝试用 Docker Compose 部署我们的应用，但容器反复重启。\n"
        "docker-compose.yml 中的服务定义：\n"
        "- web (FastAPI)\n"
        "- db (PostgreSQL 15)\n"
        "- redis (Redis 7)\n"
        "- worker (Celery)\n"
        "docker logs web 显示: 'Error: Connection refused to db:5432'\n"
        "请帮助诊断和解决这个部署问题。"
    ),
}

AUTOGPT_DIR = "AutoGPT"
AI_SETTINGS = "configs/ai_settings_customer_service.yml"


def run_customer_service_case(scenario_key: str = None, live: bool = False):
    if scenario_key and scenario_key in SUPPORT_SCENARIOS:
        goal = SUPPORT_SCENARIOS[scenario_key]
        print(f"\n🎧 客服场景: {scenario_key}")
    else:
        scenario_key = list(SUPPORT_SCENARIOS.keys())[0]
        goal = SUPPORT_SCENARIOS[scenario_key]
        print(f"\n🎧 默认客服场景: {scenario_key}")

    print(f"   AI 角色: CustomerService-GPT (技术支持 Agent)")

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
    else:
        print("\n🟡 模拟模式 —— 展示执行计划")
        print(f"{'─' * 60}")
        print(f"\n等效命令:")
        print(f"  cd AutoGPT")
        print(f"  source .venv/bin/activate")
        print(f"  {' '.join(cmd)}")

        print(f"\nAutoGPT 将自主执行以下步骤:")
        if "API" in scenario_key:
            print(f"  1. [THINK] 分析错误日志，理解错误类型和发生位置")
            print(f"  2. [web_search] 搜索 'DatabaseConnectionError Connection pool'")
            print(f"  3. [analyze_code] 用 Python 解析 traceback")
            print(f"  4. [THINK] 诊断根因：连接池耗尽（可能原因: 连接未释放/并发过高/池大小不足）")
            print(f"  5. [write_to_file] 生成解决方案文档（含代码修复建议）")
        elif "性能" in scenario_key:
            print(f"  1. [THINK] 分析性能症状（高峰时段慢 → 资源瓶颈或锁竞争）")
            print(f"  2. [web_search] 搜索 'FastAPI performance bottleneck diagnosis'")
            print(f"  3. [THINK] 列出可能原因: DB 连接池/慢查询/Redis 热Key/Nginx 配置")
            print(f"  4. [write_to_file] 生成性能排查和优化建议文档")
        else:
            print(f"  1. [THINK] 分析部署问题")
            print(f"  2. [web_search] 搜索 'Docker Compose depends_on service startup'")
            print(f"  3. [THINK] 诊断: depends_on 不等数据库就绪 → 需要 healthcheck")
            print(f"  4. [write_to_file] 生成修正后的 docker-compose.yml 和解决方案")

        print(f"\n预计 Token 消耗: ~0.1-0.2 USD (GPT-4o)")
        print(f"预计执行时间: 2-5 分钟")
        print(f"{'─' * 60}")
        print(f"\n💡 提示: 添加 --live 参数可实际运行 AutoGPT")


def main():
    parser = argparse.ArgumentParser(description="AutoGPT 开源版 - 智能客服案例")
    parser.add_argument("--scenario", type=str, choices=list(SUPPORT_SCENARIOS.keys()), help="选择客服场景")
    parser.add_argument("--live", action="store_true", help="实际运行 AutoGPT")
    parser.add_argument("--list", action="store_true", help="列出所有客服场景")

    args = parser.parse_args()

    if args.list:
        print("\n可用的客服场景:")
        for i, (key, desc) in enumerate(SUPPORT_SCENARIOS.items(), 1):
            print(f"\n  {i}. {key}")
            print(f"     {desc[:200]}...")
        return

    run_customer_service_case(scenario_key=args.scenario, live=args.live)


if __name__ == "__main__":
    main()
