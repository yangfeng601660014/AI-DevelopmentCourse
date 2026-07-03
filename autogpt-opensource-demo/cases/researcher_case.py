"""
案例 1: 行业调研 —— 使用 AutoGPT 研究员角色
布道者

目标: 深入调研一个技术领域，生成结构化研究报告

对应的 AI Settings: configs/ai_settings_researcher.yml
使用的 .env 模板:   configs/default.env

AutoGPT 将自主:
    1. 搜索多个信息源
    2. 整理和对比数据
    3. 提取关键洞察
    4. 生成报告保存到 workspace

用法:
    # 方式 1: 直接使用本脚本启动 AutoGPT
    python cases/researcher_case.py --topic "量子计算最新进展"

    # 方式 2: 手动启动 AutoGPT 并加载配置
    cd AutoGPT
    python -m autogpt \\
      --ai-settings ../configs/ai_settings_researcher.yml \\
      --goal "调研量子计算的最新进展并生成研究报告"
"""
import os
import sys
import subprocess
import argparse
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


# ═══════════════════════════════════════════════
# 预置调研课题
# ═══════════════════════════════════════════════

PRESET_TOPICS = {
    "量子计算": "调研量子计算在 2024-2025 年的最新进展，包括量子芯片突破、量子纠错算法、"
                "主要参与者（IBM/Google/IonQ）的技术路线对比、商业化进程和未来 3 年展望。",
    "AI Agent": "调研 AI Agent（智能体）技术的当前状态：包括 AutoGPT、LangGraph、CrewAI "
               "等主流框架的对比，Agent 协议（MCP/A2A）的进展，以及 Agent 在企业中的"
               "落地案例和 ROI 分析。",
    "RAG 技术": "调研检索增强生成（RAG）技术的演进：从 Naive RAG 到 Advanced RAG、"
               "Modular RAG、GraphRAG 的技术路线，向量数据库选型对比，以及在生产环境中的"
               "最佳实践和常见陷阱。",
    "大模型部署": "调研大语言模型（LLM）的推理部署方案：vLLM/TGI/LMDeploy/Ollama 等"
                 "推理框架的性能对比，量化技术（GPTQ/AWQ/GGUF）的效果评估，以及不同规模模型"
                 "的硬件选择和成本优化策略。",
}

AUTOGPT_DIR = "AutoGPT"
AI_SETTINGS = "configs/ai_settings_researcher.yml"


def run_researcher_case(topic_key: str = None, custom_topic: str = None, live: bool = False):
    """
    启动 AutoGPT 研究员，执行行业调研任务

    参数:
        topic_key:    预置课题的 key（如 "量子计算"）
        custom_topic: 自定义调研课题
        live:         是否实际调用 AutoGPT（False 时打印等效命令）
    """
    if topic_key and topic_key in PRESET_TOPICS:
        goal = PRESET_TOPICS[topic_key]
        print(f"\n📋 调研课题: {topic_key}")
    elif custom_topic:
        goal = custom_topic
        print(f"\n📋 自定义课题")
    else:
        # 默认使用第一个预置课题
        topic_key = list(PRESET_TOPICS.keys())[0]
        goal = PRESET_TOPICS[topic_key]
        print(f"\n📋 默认调研课题: {topic_key}")

    print(f"   目标: {goal[:100]}...")
    print(f"   AI 角色: ResearchAnalyst-GPT (行业调研分析师)")
    print(f"")

    # 构建 AutoGPT 命令
    ai_settings_path = os.path.join("..", AI_SETTINGS)
    cmd = [
        sys.executable, "-m", "autogpt",
        "--ai-settings", ai_settings_path,
        "--goal", goal,
    ]

    if live:
        print("🚀 启动 AutoGPT（真实执行模式）...")
        print(f"   命令: {' '.join(cmd)}")
        cd_dir = os.path.join(os.path.dirname(__file__), "..", AUTOGPT_DIR)
        if os.path.isdir(cd_dir):
            subprocess.run(cmd, cwd=cd_dir)
        else:
            print(f"\n❌ 未找到 AutoGPT 目录: {cd_dir}")
            print(f"   请先运行: bash scripts/install.sh")
    else:
        # 模拟模式 —— 展示执行计划
        print("🟡 模拟模式 —— 展示 AutoGPT 将执行的计划")
        print(f"{'─' * 60}")
        print(f"\n等效命令:")
        print(f"  cd AutoGPT")
        print(f"  source .venv/bin/activate")
        print(f"  {' '.join(cmd)}")
        print(f"\nAutoGPT 将自主执行以下步骤:")
        print(f"  1. [web_search] 搜索 '{topic_key or custom_topic}' 的相关资料")
        print(f"  2. [web_search] 深度搜索子话题（技术路线/市场数据/竞争格局）")
        print(f"  3. [web_browse] 浏览搜索结果中的关键页面")
        print(f"  4. [analyze_code] 用 Python 整理和对比收集到的数据")
        print(f"  5. [write_to_file] 生成结构化调研报告（Markdown）")
        print(f"\n预计 Token 消耗: ~0.3-0.5 USD (GPT-4o)")
        print(f"预计执行时间: 3-8 分钟")
        print(f"{'─' * 60}")

        # 展示大纲预览
        print(f"\n📄 预期报告大纲:")
        sections = [
            "1. 执行摘要",
            "2. 技术概述与核心概念",
            "3. 主要参与者和技术路线对比",
            "4. 市场数据与商业化进程",
            "5. 关键趋势与未来展望",
            "6. 结论与建议",
        ]
        for s in sections:
            print(f"   {s}")

        print(f"\n💡 提示: 添加 --live 参数可实际运行 AutoGPT")


def main():
    parser = argparse.ArgumentParser(
        description="AutoGPT 开源版 - 行业调研案例",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--topic", type=str, choices=list(PRESET_TOPICS.keys()),
                        help="选择预置调研课题")
    parser.add_argument("--custom", type=str, help="自定义调研课题")
    parser.add_argument("--live", action="store_true", help="实际运行 AutoGPT")
    parser.add_argument("--list", action="store_true", help="列出所有预置课题")

    args = parser.parse_args()

    if args.list:
        print("\n可用的预置调研课题:")
        for i, (key, desc) in enumerate(PRESET_TOPICS.items(), 1):
            print(f"\n  {i}. {key}")
            print(f"     {desc[:120]}...")
        return

    run_researcher_case(
        topic_key=args.topic,
        custom_topic=args.custom,
        live=args.live,
    )


if __name__ == "__main__":
    main()
