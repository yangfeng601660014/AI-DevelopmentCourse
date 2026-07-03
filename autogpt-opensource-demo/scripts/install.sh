#!/usr/bin/env bash
# ============================================================
# AutoGPT 开源版一键安装脚本
# 布道者
#
# 用法:
#   bash install.sh           # 完整安装
#   bash install.sh --docker  # Docker 方式安装
#   bash install.sh --local   # 本地 pip 安装
# ============================================================
set -euo pipefail

AUTOGPT_REPO="https://github.com/Significant-Gravitas/AutoGPT.git"
AUTOGPT_DIR="AutoGPT"
BRANCH="stable"
VENV_DIR=".venv"

echo "============================================"
echo "   AutoGPT 开源版 安装脚本"
echo "   来源: $AUTOGPT_REPO"
echo "   分支: $BRANCH"
echo "============================================"
echo ""

MODE="${1:---local}"

install_local() {
    echo "[1/5] 检查 Python 版本..."
    python_version=$(python3 --version 2>&1 | awk '{print $2}')
    echo "  检测到 Python $python_version"

    echo "[2/5] 克隆 AutoGPT 仓库..."
    if [[ -d "$AUTOGPT_DIR" ]]; then
        echo "  AutoGPT 目录已存在，更新..."
        cd "$AUTOGPT_DIR" && git pull origin "$BRANCH" && cd ..
    else
        git clone -b "$BRANCH" "$AUTOGPT_REPO" "$AUTOGPT_DIR"
    fi

    echo "[3/5] 创建虚拟环境..."
    python3 -m venv "$AUTOGPT_DIR/$VENV_DIR"
    source "$AUTOGPT_DIR/$VENV_DIR/bin/activate" 2>/dev/null || \
        source "$AUTOGPT_DIR/$VENV_DIR/Scripts/activate" 2>/dev/null

    echo "[4/5] 安装依赖..."
    cd "$AUTOGPT_DIR"
    pip install --upgrade pip
    pip install -r requirements.txt

    echo "[5/5] 配置环境..."
    if [[ ! -f ".env" ]]; then
        cp .env.template .env
        echo ""
        echo "⚠️  请编辑 $PWD/.env 文件，填入你的 OpenAI API Key:"
        echo "   OPENAI_API_KEY=sk-xxxxxxxxxxxxx"
    fi

    cd ..
    echo ""
    echo "✅ AutoGPT 本地安装完成!"
    echo "   配置目录: $AUTOGPT_DIR"
    echo "   运行命令: cd $AUTOGPT_DIR && source $VENV_DIR/bin/activate && python -m autogpt"
}

install_docker() {
    echo "[1/3] 检查 Docker..."
    docker --version

    echo "[2/3] 克隆 AutoGPT 仓库..."
    if [[ -d "$AUTOGPT_DIR" ]]; then
        cd "$AUTOGPT_DIR" && git pull origin "$BRANCH" && cd ..
    else
        git clone -b "$BRANCH" "$AUTOGPT_REPO" "$AUTOGPT_DIR"
    fi

    echo "[3/3] 配置环境..."
    cd "$AUTOGPT_DIR"
    if [[ ! -f ".env" ]]; then
        cp .env.template .env
    fi
    cd ..

    echo ""
    echo "✅ AutoGPT Docker 安装完成!"
    echo "   运行命令: cd $AUTOGPT_DIR && docker compose run --rm auto-gpt"
}

case "$MODE" in
    --docker)
        install_docker
        ;;
    --local|*)
        install_local
        ;;
esac

echo ""
echo "============================================"
echo "   下一步："
echo "   1. 配置 .env 文件中的 API Key"
echo "   2. 运行: python main.py --help"
echo "============================================"
