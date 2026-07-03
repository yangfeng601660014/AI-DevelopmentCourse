"""
案例 3: 数据分析 —— 使用 AutoGPT 数据分析师角色
布道者

目标: 编写 Python 代码生成模拟数据并进行完整的数据分析

对应的 AI Settings: configs/ai_settings_analyst.yml

AutoGPT 将自主:
    1. 生成模拟数据集
    2. 执行 EDA（探索性数据分析）
    3. 生成可视化图表
    4. 撰写分析报告

用法:
    python cases/analyst_case.py
    python cases/analyst_case.py --live
"""
import os
import sys
import argparse

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

ANALYSIS_GOAL = (
    "使用 Python 执行以下数据分析任务：\n"
    "1. 用 numpy/pandas 生成一个电商销售模拟数据集（至少 1000 行），包含字段：\n"
    "   日期、产品类别（电子产品/服装/食品/家居）、销售额、销量、客户评分、地区、是否促销。\n"
    "2. 执行 EDA：汇总统计、缺失值检查、数据类型转换。\n"
    "3. 分析以下问题并生成可视化图表：\n"
    "   - 各产品类别的销售额占比（饼图）\n"
    "   - 按月销售额趋势（折线图）\n"
    "   - 促销 vs 非促销的销售额对比（柱状图）\n"
    "   - 客户评分分布（直方图）\n"
    "   - 各地区销售额热力图\n"
    "4. 提炼 5 条关键业务洞察。\n"
    "5. 将所有图表和洞察汇总为一份数据分析报告（analysis_report.md），保存到文件。\n"
    "6. 输出报告的摘要到控制台。"
)

AUTOGPT_DIR = "AutoGPT"
AI_SETTINGS = "configs/ai_settings_analyst.yml"


def run_analyst_case(live: bool = False):
    print("\n📊 数据分析案例")
    print(f"   AI 角色: DataAnalyst-GPT (数据科学家)")

    ai_settings_path = os.path.join("..", AI_SETTINGS)
    cmd = [
        sys.executable, "-m", "autogpt",
        "--ai-settings", ai_settings_path,
        "--goal", ANALYSIS_GOAL,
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
        print(f"  1. [THINK] 规划数据分析步骤")
        print(f"  2. [write_to_file] 编写数据生成脚本 generate_data.py")
        print(f"  3. [execute_python_file] 运行脚本生成模拟数据")
        print(f"  4. [write_to_file] 编写 EDA 分析脚本 eda_analysis.py")
        print(f"  5. [execute_python_file] 运行 EDA → 打印统计摘要")
        print(f"  6. [write_to_file] 编写可视化脚本 visualizations.py")
        print(f"  7. [execute_python_file] 运行可视化 → 生成 PNG 图表")
        print(f"  8. [write_to_file] 汇总洞察，生成 analysis_report.md")
        print(f"\n预计 Token 消耗: ~0.3-0.5 USD (GPT-4o)")
        print(f"预计执行时间: 5-10 分钟")
        print(f"{'─' * 60}")
        print(f"\n📊 预期产出图表:")
        for i, chart in enumerate([
            "pie_chart.png  - 产品类别销售额占比",
            "trend.png      - 月度销售额趋势",
            "promo_bar.png  - 促销 vs 非促销对比",
            "rating_hist.png- 客户评分分布",
            "heatmap.png   - 地区销售额热力图",
        ], 1):
            print(f"   {i}. {chart}")
        print(f"   + analysis_report.md - 完整的数据分析报告")
        print(f"\n💡 提示: 添加 --live 参数可实际运行 AutoGPT")


def main():
    parser = argparse.ArgumentParser(description="AutoGPT 开源版 - 数据分析案例")
    parser.add_argument("--live", action="store_true", help="实际运行 AutoGPT")
    args = parser.parse_args()
    run_analyst_case(live=args.live)


if __name__ == "__main__":
    main()
