import asyncio
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

from src.config import TELEGRAM_BOT_TOKEN
from src.agent import ask_agent

# 設定日誌
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """處理 /start 指令"""
    await update.message.reply_text(
        "您好！我是 Tiny Agent 🤖\n"
        "我目前已經連上 Ollama (gemma4)，並具備網頁搜尋能力。\n"
        "請直接輸入您想問的問題或任務！"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """處理使用者傳送的文字訊息"""
    user_text = update.message.text
    
    # 傳送處理中的提示
    processing_msg = await update.message.reply_text("🤔 正在思考與查詢中... (可能會需要幾十秒)")
    
    try:
        # 由於 ask_agent 是同步的網路呼叫，為了不阻塞 TG Bot，使用 asyncio.to_thread
        reply = await asyncio.to_thread(ask_agent, user_text)
        
        # 將結果編輯更新到原來的訊息上
        await processing_msg.edit_text(reply)
    except Exception as e:
        await processing_msg.edit_text(f"❌ 發生錯誤：{str(e)}")

def main():
    if not TELEGRAM_BOT_TOKEN or TELEGRAM_BOT_TOKEN == "your_telegram_bot_token_here":
        print("⚠️ 尚未設定 TELEGRAM_BOT_TOKEN！請至 .env 檔案中填寫。")
        return
        
    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    print("🚀 Tiny Agent 啟動中... (按 Ctrl+C 停止)")
    app.run_polling()

if __name__ == '__main__':
    main()
