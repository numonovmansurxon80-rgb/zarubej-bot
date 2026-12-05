import telebot, os, subprocess, time, json
from telebot.types import InlineKeyboardMarkup as M, InlineKeyboardButton as B
from flask import Flask
import threading
app = Flask(__name__)
@app.route('/')
def home():
    return "Bot is running"
threading.Thread(target=lambda: app.run(host="0.0.0.0", port=int(os.getenv("PORT", 10000))), daemon=True).start()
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
    t=txt(lang); kb=M(); kb.add(B(t['b1'],callback_data="m1")); kb.add(B(t['b2'],callback_data="m2")); kb.add(B(t['b3'],callback_data="m3")); kb.add(B(t['b4'],callback_data="m4")); kb.add(B(t['b5'],callback_data="m5")); kb.add(B(t['b6'],callback_data="m6")); return kb
def back_kb(lang):
    kb=M(); kb.add(B(txt(lang)['back'],callback_data="back")); return kb
@bot.message_handler(commands=['start'])
def start(m):
    bot.send_message(m.chat.id, txt(L.get(m.chat.id,'uz'))['ch'], reply_markup=lang_kb())
@bot.callback_query_handler(func=lambda c: c.data.startswith("lang_"))
def setlang(c):
    lang=c.data[5:]; L[c.chat.id]=lang; bot.edit_message_text(txt(lang)['h'], c.chat.id, c.message.id, reply_markup=menu_kb(lang))
@bot.callback_query_handler(func=lambda c: c.data.startswith("m"))
def mode_set(c):
    mp={"m1":"music","m2":"insta","m3":"yt","m4":"tiktok","m5":"pint","m6":"lang"}
    if c.data=="m6":
        bot.edit_message_text(txt(L.get(c.chat.id,'uz'))['ch'], c.chat.id, c.message.id, reply_markup=lang_kb()); return
    MODE[c.chat.id]=mp[c.data]; bot.edit_message_text("Musiqa nomini yoz:" if mp[c.data]=="music" else "Link yuboring:", c.chat.id, c.message.id, reply_markup=back_kb(L.get(c.chat.id,'uz')))
@bot.callback_query_handler(func=lambda c: c.data=="back")
def back(c):
    bot.edit_message_text(txt(L.get(c.chat.id,'uz'))['h'], c.chat.id, c.message.id, reply_markup=menu_kb(L.get(c.chat.id,'uz')))
@bot.callback_query_handler(func=lambda c: c.data.startswith("song_"))
def pick_song(c):
    idx=int(c.data[5:]); items=MUSIC.get(c.chat.id,[])
    if idx>=len(items): return
    it=items[idx]; lang=L.get(c.chat.id,'uz'); bot.edit_message_text(txt(lang)['wait'], c.chat.id, c.message.id)
    try:
        subprocess.run(["yt-dlp","-f","bestaudio","-o","song.%(ext)s","--user-agent","Mozilla/5.0","--extractor-args","youtube:player_client=android","--no-playlist",it['url']], timeout=120)
        for f in os.listdir("."):
            if f.startswith("song."):
                with open(f,"rb") as fil: bot.send_audio(c.chat.id, fil, title=it['title'], performer=it.get('uploader',''))
                os.remove(f); return
        bot.send_message(c.chat.id, txt(lang)['not'])
    except Exception as e: bot.send_message(c.chat.id, f"Xatolik: {e}")
@bot.message_handler(func=lambda m: True)
def handle(m):
    lang=L.get(m.chat.id,'uz'); t=txt(lang); mode=MODE.get(m.chat.id,"")
    if not mode:
        bot.send_message(m.chat.id, t['h'], reply_markup=menu_kb(lang)); return
    if mode=="music":
        q=m.text.strip(); bot.send_message(m.chat.id, t['wait'])
        try:
            r=subprocess.run(["yt-dlp","--flat-playlist","-J",f"ytsearch10:{q}","--user-agent","Mozilla/5.0","--extractor-args","youtube:player_client=android"], capture_output=True, text=True, timeout=60)
            data=json.loads(r.stdout); items=[]
            for e in data.get('entries',[])[:10]:
                items.append({'title':e.get('title',''),'uploader':e.get('uploader',''),'url':e.get('url','') if e.get('url','').startswith('http') else f"https://www.youtube.com/watch?v={e.get('id','')}"})
            if not items: bot.send_message(m.chat.id, t['not']); return
            MUSIC[m.chat.id]=items; kb=M(); msg=t['choose']+"\n\n"
            for i,it in enumerate(items,1):
                msg+=f"{i}. {it['uploader']} - {it['title']}\n"; kb.add(B(f"{i}. {it['uploader']} - {it['title']}"[:60], callback_data=f"song_{i-1}"))
            bot.send_message(m.chat.id, msg, reply_markup=kb)
        except Exception as e: bot.send_message(m.chat.id, f"Xatolik: {e}")
        return
    url=m.text.strip(); bot.send_message(m.chat.id, t['wait'])
    try:
        cmd=["yt-dlp","-f","mp4","-o","vid.%(ext)s","--user-agent","Mozilla/5.0","--no-playlist",url]
        subprocess.run(cmd, timeout=120)
        for f in os.listdir("."):
            if f.startswith("vid."):
                with open(f,"rb") as fil: bot.send_video(m.chat.id, fil)
                os.remove(f); return
        bot.send_message(m.chat.id, t['not'])
    except Exception as e: bot.send_message(m.chat.id, f"Xatolik: {e}")
print("Bot ishga tushdi...")
while True:
    try: bot.polling(none_stop=True, timeout=60)
    except Exception as e: print("Qayta ulanaman...",e); time.sleep(5)
        
