"""
AutoGPT 开源版 Demo —— 主启动器
布道者

基于 GitHub 开源项目 Significant-Gravitas/AutoGPT 的实战演示。
提供 4 个场景的即用配置和一键启动。

用法:
    python main.py                          # 交互式菜单
    python main.py --install                # 一键安装 AutoGPT
    python main.py --case researcher        # 运行调研案例
    python main.py --case developer         # 运行开发案例
    python main.py --case analyst           # 运行数据分析案例
    python main.py --case service           # 运行客服案例
    python main.py --case all --live        # 全部案例实际运行
    python main.py --check                  # 检查 AutoGPT 安装状态
"""
import os
import sys
import argparse
import subprocess
import textwrap
from datetime import datetime

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich import box

console = Console()

AUTOGPT_DIR = "AutoGPT"
AUTOGPT_REPO = "https://github.com/Significant-Gravitas/AutoGPT.git"
BRANCH = "stable"

WELCOME = r"""
╔══════════════════════════════════════════════════════════════╗
║       🤖 AutoGPT 开源版 实战 Demo                          ║
║     Based on Significant-Gravitas/AutoGPT                   ║
║     4 场景 · 即用配置 · 一键启动                            ║
╚══════════════════════════════════════════════════════════════╝
"""


def print_header():
    console.print(WELCOME, style="bold cyan")
    console.print(Panel.fit(
        "[bold]AutoGPT[/bold] 是 GitHub 上最知名的自主 AI Agent 开源项目。\n"
        "本 Demo 基于 [link=https://github.com/Significant-Gravitas/AutoGPT]Significant-Gravitas/AutoGPT[/link] 官方仓库，\n"
        "提供了 4 个实用场景的完整配置和即用启动脚本。\n\n"
        "[dim]布道者出品 | 来源: GitHub 开源版 | 需要 OpenAI API Key[/dim]",
        border_style="blue",
    ))


def check_autogpt_installed() -> dict:
    """检查 AutoGPT 是否已安装"""
    status = {
        "repo_exists": os.path.isdir(AUTOGPT_DIR),
        "env_configured": False,
        "deps_installed": False,
    }
    if status["repo_exists"]:
        status["env_configured"] = os.path.isfile(os.path.join(AUTOGPT_DIR, ".env"))
        # 检查依赖
        req_file = os.path.join(AUTOGPT_DIR, "requirements.txt")
        status["deps_installed"] = os.path.isfile(req_file)
    return status


def print_status():
    """输出安装状态"""
    status = check_autogpt_installed()
    table = Table(title="📊 AutoGPT 安装状态", show_header=True, box=box.ROUNDED)
    table.add_column("检查项", style="bold")
    table.add_column("状态")
    table.add_column("说明")

    table.add_row(
        "AutoGPT 仓库",
        "[green]✅ 已克隆[/green]" if status["repo_exists"] else "[red]❌ 未安装[/red]",
        f"{AUTOGPT_DIR}/" if status["repo_exists"] else f"需从 {AUTOGPT_REPO} 克隆",
    )
    table.add_row(
        ".env 配置",
        "[green]✅ 已配置[/green]" if status["env_configured"] else "[yellow]⚠️ 未配置[/yellow]",
        "编辑 .env 填入 OPENAI_API_KEY",
    )
    table.add_row(
        "Python 依赖",
        "[green]✅ 已安装[/green]" if status["deps_installed"] else "[yellow]⚠️ 未验证[/yellow]",
        "pip install -r requirements.txt",
    )

    console.print(table)
    return status


def install_autogpt():
    """安装 AutoGPT"""
    console.print("\n[bold]🚀 开始安装 AutoGPT...[/bold]\n")

    # Step 1: 克隆
    if not os.path.isdir(AUTOGPT_DIR):
        console.print(f"[1/4] 克隆 AutoGPT 仓库 ({AUTOGPT_REPO})...")
        try:
            subprocess.run(
                ["git", "clone", "-b", BRANCH, AUTOGPT_REPO, AUTOGPT_DIR],
                check=True,
            )
            console.print("  ✅ 仓库已克隆")
        except subprocess.CalledProcessError as e:
            console.print(f"  [red]❌ 克隆失败: {e}[/red]")
            console.print(f"  [yellow]请手动执行:[/yellow] git clone -b {BRANCH} {AUTOGPT_REPO}")
            return False
    else:
        console.print("[1/4] AutoGPT 目录已存在，跳过克隆")

    # Step 2: 配置
    console.print("[2/4] 配置 .env...")
    env_path = os.path.join(AUTOGPT_DIR, ".env")
    env_template = os.path.join(AUTOGPT_DIR, ".env.template")
    if not os.path.isfile(env_path):
        if os.path.isfile(env_template):
            import shutil
            shutil.copy(env_template, env_path)
    # 复制默认配置
    with open(env_path, "a") as f:
        f.write("\n# AutoGPT Demo 额外配置 (布道者)\n")
        f.write("SMART_LLM_MODEL=gpt-4o\n")
        f.write("FAST_LLM_MODEL=gpt-4o-mini\n")
    console.print(f"  ✅ .env 已创建: {env_path}")
    console.print(f"  [yellow]⚠️ 请编辑此文件，填入 OPENAI_API_KEY=sk-xxxxx[/yellow]")

    # Step 3: 虚拟环境
    console.print("[3/4] 创建虚拟环境...")
    venv_dir = os.path.join(AUTOGPT_DIR, ".venv")
    if not os.path.isdir(venv_dir):
        subprocess.run([sys.executable, "-m", "venv", venv_dir], check=True)
    console.print("  ✅ 虚拟环境已创建")

    # Step 4: 安装依赖
    console.print("[4/4] 安装 Python 依赖...")
    pip_cmd = os.path.join(venv_dir, "Scripts", "pip.exe") if os.name == "nt" \
              else os.path.join(venv_dir, "bin", "pip")
    if os.path.isfile(pip_cmd):
        subprocess.run([pip_cmd, "install", "-r", os.path.join(AUTOGPT_DIR, "requirements.txt")])
    else:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r",
                        os.path.join(AUTOGPT_DIR, "requirements.txt")])
    console.print("  ✅ 依赖安装完成")

    console.print("\n[bold green]✅ AutoGPT 安装完成！[/bold green]\n")
    return True


def run_case(case_name: str, live: bool = False):
    """运行指定案例"""
    case_scripts = {
        "researcher": "cases/researcher_case.py",
        "developer": "cases/developer_case.py",
        "analyst": "cases/analyst_case.py",
        "service": "cases/customer_service_case.py",
    }
    if case_name not in case_scripts:
        console.print(f"[red]未知案例: {case_name}[/red]")
        return

    script = case_scripts[case_name]
    cmd = [sys.executable, script]
    if live:
        cmd.append("--live")

    console.print(f"\n[bold cyan]启动案例: {case_name}[/bold cyan]")
    subprocess.run(cmd)


def show_case_menu():
    """显示案例菜单"""
    cases_table = Table(title="📋 可用案例场景", show_header=True, box=box.ROUNDED)
    cases_table.add_column("#", width=4)
    cases_table.add_column("场景", style="bold")
    cases_table.add_column("AI 角色")
    cases_table.add_column("AutoGPT 配置")
    cases_table.add_column("目标")

    cases = [
        ("1", "🔍 行业调研", "ResearchAnalyst-GPT", "ai_settings_researcher.yml",
         "调研技术领域，生成结构化报告"),
        ("2", "💻 代码开发", "FullStackDev-GPT", "ai_settings_developer.yml",
         "从需求到代码+测试+文档全流程"),
        ("3", "📊 数据分析", "DataAnalyst-GPT", "ai_settings_analyst.yml",
         "生成数据→EDA→可视化→报告"),
        ("4", "🎧 智能客服", "CustomerService-GPT", "ai_settings_customer_service.yml",
         "诊断技术问题，提供解决方案"),
    ]
    for case in cases:
        cases_table.add_row(*case)
    console.print(cases_table)


def interactive_mode():
    """交互式模式"""
    status = print_status()

    if not status["repo_exists"]:
        if Confirm.ask("\nAutoGPT 尚未安装，是否立即安装?", default=True):
            if install_autogpt():
                print_status()
        else:
            console.print("[yellow]跳过安装，部分功能不可用[/yellow]")

    while True:
        console.print("\n[bold cyan]请选择操作:[/bold cyan]")
        console.print("  [cyan]1.[/cyan] 🚀 安装/重装 AutoGPT")
        console.print("  [cyan]2.[/cyan] 📋 查看可用案例")
        console.print("  [cyan]3.[/cyan] 🔍 行业调研案例")
        console.print("  [cyan]4.[/cyan] 💻 代码开发案例")
        console.print("  [cyan]5.[/cyan] 📊 数据分析案例")
        console.print("  [cyan]6.[/cyan] 🎧 智能客服案例")
        console.print("  [cyan]7.[/cyan] ⚡ 全部案例（--live 模式）")
        console.print("  [cyan]8.[/cyan] 📊 安装状态检查")
        console.print("  [cyan]q.[/cyan] 退出")

        choice = Prompt.ask("\n请输入选项", default="3")

        if choice == "q":
            console.print("[yellow]感谢使用 AutoGPT 开源版 Demo！布道者出品[/yellow]")
            break
        elif choice == "1":
            install_autogpt()
        elif choice == "2":
            show_case_menu()
        elif choice == "3":
            run_case("researcher")
        elif choice == "4":
            run_case("developer")
        elif choice == "5":
            run_case("analyst")
        elif choice == "6":
            run_case("service")
        elif choice == "7":
            use_live = Confirm.ask("是否使用真实 LLM 运行？", default=False)
            for name in ["researcher", "developer", "analyst", "service"]:
                run_case(name, live=use_live)
        elif choice == "8":
            print_status()
        else:
            console.print("[red]无效选项[/red]")


def main():
    parser = argparse.ArgumentParser(
        description="AutoGPT 开源版 Demo —— 基于 Significant-Gravitas/AutoGPT",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
            示例:
              python main.py                         交互模式
              python main.py --install               安装 AutoGPT
              python main.py --case researcher       调研案例（模拟）
              python main.py --case developer --live 开发案例（真实执行）
              python main.py --check                 检查安装状态
        """),
    )
    parser.add_argument("--install", action="store_true", help="安装 AutoGPT")
    parser.add_argument("--case", type=str,
                        choices=["researcher", "developer", "analyst", "service", "all"],
                        help="运行指定案例")
    parser.add_argument("--live", action="store_true", help="真实执行（调用 AutoGPT）")
    parser.add_argument("--check", action="store_true", help="检查安装状态")
    parser.add_argument("--list", action="store_true", help="列出所有案例")

    args = parser.parse_args()
    print_header()

    if args.check:
        print_status()
        return

    if args.list:
        show_case_menu()
        return

    if args.install:
        install_autogpt()
        return

    if args.case == "all":
        use_live = args.live
        for name in ["researcher", "developer", "analyst", "service"]:
            run_case(name, live=use_live)
        return

    if args.case:
        run_case(args.case, live=args.live)
        return

    interactive_mode()


if __name__ == "__main__":
    main()
