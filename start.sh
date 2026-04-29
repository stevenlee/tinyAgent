#!/bin/bash

# 切換到腳本所在的目錄
cd "$(dirname "$0")"

# 檢查 venv 是否存在，不存在則自動建立並安裝
if [ ! -d "venv" ]; then
    echo "🔍 找不到虛擬環境，正在自動建立並安裝套件..."
    python3 -m venv venv
    source venv/bin/activate
    pip install --upgrade pip
    pip install -r requirements.txt
else
    # 啟動虛擬環境
    source venv/bin/activate
fi

# 設定 PYTHONPATH 確保可以正確 import src 裡的東西
export PYTHONPATH=$PYTHONPATH:.

# 執行主程式
echo "🚀 Tiny Agent 啟動中..."
python src/main.py
