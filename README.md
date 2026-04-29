# Tiny Agent 🤖

Tiny Agent 是一個基於 LangChain 與 ReAct 架構的個人 AI 助理。它專為部署在私有伺服器（如 DGX Spark）上設計，可以連接本地的 Ollama 或 vLLM 模型，並具備聯網搜尋、郵件收發以及 Telegram 互動能力。

## 🌟 主要功能

- **Telegram 互動**：透過 Telegram Bot 隨時隨地對助理下達指令。
- **聯網搜尋**：整合 DuckDuckGo，讓助理能查詢最新的即時資訊。
- **郵件處理**：支援透過 SMTP/IMAP 協議發送郵件與檢查收件匣。
- **私有雲部署**：完全支援本地 Ollama (如 `gemma4`) 或 vLLM (如 `gpt-oss-20b`) 模型。

---

## 🛠️ 環境設定

在啟動之前，請先將專案根目錄下的 `.env.example` 複製為 `.env`，並填入必要的資訊：

```bash
cp .env.example .env
```

必填欄位說明：
- `TELEGRAM_BOT_TOKEN`: 你的 Telegram Bot Token (找 @BotFather 申請)。
- `OLLAMA_API_BASE`: Ollama 的 API 地址 (例如 `http://192.168.1.103:11434/v1`)。
- `EMAIL_ACCOUNT` & `EMAIL_PASSWORD`: 用於收發信的帳號與應用程式密碼。

---

## 🚀 啟動方式

本專案支援 **本地啟動** (用於開發測試) 與 **Docker 啟動** (用於穩定生產環境)。

### 方式 A：本地啟動 (推薦開發時使用)

我們提供了一個自動化腳本，會自動建立虛擬環境、安裝套件並啟動。

```bash
# 啟動腳本
./start.sh
```

### 方式 B：Docker 啟動 (生產環境)

使用 Docker Compose 可以快速完成容器化部署。

```bash
# 啟動服務 (背景執行)
docker-compose up -d --build

```

---

## 📁 專案架構

- `src/main.py`: Telegram Bot 進入點。
- `src/agent.py`: Agent 核心邏輯與 ReAct 流程設定。
- `src/tools/`: 各種擴充工具 (Web Search, Email Ops)。
- `docker-compose.yml`: Docker 部署設定檔。
- `start.sh`: 本地啟動自動化腳本。

---

## 📝 注意事項

- 如果使用 Gmail，請務必開啟「兩步驟驗證」並申請「應用程式密碼」作為 `EMAIL_PASSWORD`。
- 本專案預設使用 `ReAct` 架構，對於 8B 以上的模型有較佳的穩定性。
