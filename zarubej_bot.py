import telebot, os, subprocess, time, json
from telebot.types import InlineKeyboardMarkup as M, InlineKeyboardButton as B
from flask import Flask
import threading
app = Flask(__name__)
@app.route('/')
def home():
    return "Bot is running"
threading.Thread(target=lambda: app.run(host="0.0.0.0", port=int(os.getenv("PORT", 10000))), daemon=True).start()
TOKEN = os.getenv("TOKEN") or input("Token ni kiriting: ")
bot = telebot.TeleBot(TOKEN)
L = {}
MODE = {}
MUSIC = {}
def txt(lang):
    if lang == 'ru':
        return {'ch':"Privet! Viberi yazik:",'h':"Glavnoe menyu:",'b1':"🎵 Muzika",'b2':"📸 Instagram",'b3':"🎬 YouTube",'b4':"🎵 TikTok",'b5':"📌 Pinterest",'b6':"🌐 Til",'wait':"Biroz kutib turing... ⏳",'not':"Topilmadi 😔",'back':"⬅️ Orqaga",'choose':"Qo'shiqni tanlang:"}
    if lang == 'en':
        return {'ch':"Hello! Choose:",'h':"Main menu:",'b1':"🎵 Music",'b2':"📸 Instagram",'b3':"🎬 YouTube",'b4':"🎵 TikTok",'b5':"📌 Pinterest",'b6':"🌐 Language",'wait':"Biroz kutib turing... ⏳",'not':"Not found 😔",'back':"⬅️ Back",'choose':"Tanlang / Choose song:"}
    return {'ch':"Salom! Tilni tanla:",'h':"Asosiy menyu:",'b1':"🎵 Musiqa",'b2':"
    
