import telebot, os, subprocess, time, json
from telebot.types import InlineKeyboardMarkup as M, InlineKeyboardButton as B
TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN)
L = {}
MODE = {}
MUSIC = {}

def txt(lang):
    if lang == 'ru':
        return {'ch':"Privet! Viberi yazik:",'h':"Glavnoe menyu:",'b1':"🎵 Muzika",'b2':"📸 Instagram",'b3':"🎬 YouTube",'b4':"🎵 TikTok",'b5':"📌 Pinterest",'b6':"🌐 Til",'wait':"Biroz kutib turing... ⏳",'not':"Topilmadi 😔",'back':"⬅️ Orqaga",'choose':"Qo'shiqni tanlang:"}
    if lang == 'en':
        return {'ch':"Hello! Choose:",'h':"Main menu:",'b1':"🎵 Music",'b2':"📸 Instagram",'b3':"🎬 YouTube",'b4':"🎵 TikTok",'b5':"📌 Pinterest",'b6':"🌐 Language",'wait':"Biroz kutib turing... ⏳",'not':"Not found 😔",'back':"⬅️ Back",'choose':"Tanlang / Choose song:"}
    return {'ch':"Salom! Tilni tanla:",'h':"Asosiy menyu:",'b1':"🎵 Musiqa",'b2':"📸 Instagram",'b3':"🎬 YouTube",'b4':"🎵 TikTok",'b5':"📌 Pinterest",'b6':"🌐 Til",'wait':"Biroz kutib turing... ⏳",'not':"Topilmadi 😔",'back':"⬅️ Orqaga",'choose':"Qo'shiqni tanlang:"}

def lang_kb():
    kb=M(); kb.add(B("Uzbek",callback_data="lang_uz")); kb.add(B("Rus",callback_data="lang_ru")); kb.add(B("English",callback_data="lang_en")); return kb
def menu_kb(lang):
    t=txt(lang); kb=M(); kb.add(B(t['b1'],callback_data="m1")); kb.add(B(t
                                                                         
