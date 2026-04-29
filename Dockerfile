# 使用官方的 Python 輕量級映像檔
FROM python:3.11-slim

# 設定工作目錄
WORKDIR /app

# 安裝系統層級的依賴 (例如編譯套件或必要的網路工具)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 複製 requirements.txt 並安裝 Python 套件
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 複製專案原始碼
COPY . .

# 設定環境變數
ENV PYTHONUNBUFFERED=1

# 執行主程式
CMD ["python", "-m", "src.main"]
