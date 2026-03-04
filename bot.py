import os
import google.generativeai as genai
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from PIL import Image
import requests

# ENV Variables
BOT_TOKEN = os.getenv("BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Gemini Config
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

# Start Command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Assalamu Alaikum 🌸\nআমি Talha এর দ্বারা তৈরি একটি AI Bot.\nআপনি আমাকে যেকোনো প্রশ্ন করতে পারেন। ছবি পাঠালেও বিশ্লেষণ করবো।"
    )

# Text Message Handle
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text.lower()

    # Creator answer
    if "kar dara" in user_text or "ke banai" in user_text:
        await update.message.reply_text("আমি Talha এর দ্বারা তৈরি। 🤖")
        return

    response = model.generate_content(update.message.text)
    await update.message.reply_text(response.text)

# Image Handle
async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    photo = update.message.photo[-1]
    file = await photo.get_file()
    file_path = "image.jpg"
    await file.download_to_drive(file_path)

    img = Image.open(file_path)

    response = model.generate_content(["এই ছবিটি বিশ্লেষণ করুন", img])
    await update.message.reply_text(response.text)

# Main
app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
app.add_handler(MessageHandler(filters.PHOTO, handle_photo))

print("Bot Running...")
app.run_polling()
