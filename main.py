from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import os

from market import get_xau_price
from strategy import analyze
from risk import lot_calc

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 XAUUSD PRO BOT\n\n"
        "/scalp  → Scalping M5\n"
        "/intraday → Intraday M15\n"
        "/lot 50000 5 → hitung lot\n\n"
        "⚠️ Gunakan risk management"
    )

async def scalp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    price = get_xau_price()
    if not price:
        await update.message.reply_text("❌ Gagal ambil harga XAUUSD")
        return

    data = analyze(price, "M5")
    await send_signal(update, data, price, "M5")

async def intraday(update: Update, context: ContextTypes.DEFAULT_TYPE):
    price = get_xau_price()
    if not price:
        await update.message.reply_text("❌ Gagal ambil harga XAUUSD")
        return

    data = analyze(price, "M15")
    await send_signal(update, data, price, "M15")

async def send_signal(update, data, price, tf):
    msg = (
        f"📊 XAUUSD PRO SIGNAL\n\n"
        f"TF: {tf}\n"
        f"Harga sekarang: {price}\n"
        f"Trend: {data['trend']}\n\n"
        f"Entry: {data['side']} {data['entry']}\n"
        f"SL: {data['sl']}\n"
        f"TP: {data['tp']}\n"
        f"RR: 1:2\n\n"
        f"⚠️ Tunggu konfirmasi candle"
    )
    await update.message.reply_text(msg)

async def lot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        balance = float(context.args[0])
        sl = float(context.args[1])
        lot = lot_calc(balance, sl)
        await update.message.reply_text(
            f"💰 Modal: {balance}\n"
            f"📉 SL: {sl} pips\n"
            f"📦 Lot disarankan: {lot}"
        )
    except:
        await update.message.reply_text("❌ Format salah\nContoh: /lot 50000 5")

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("scalp", scalp))
    app.add_handler(CommandHandler("intraday", intraday))
    app.add_handler(CommandHandler("lot", lot))

    print("BOT XAUUSD PRO RUNNING...")
    app.run_polling()

if __name__ == "__main__":
    main()