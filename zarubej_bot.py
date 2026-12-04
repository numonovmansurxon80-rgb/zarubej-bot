import telebot, os, subprocess, time
from telebot.types import InlineKeyboardMarkup as M
from telebot.types import InlineKeyboardButton as B
TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN, timeout=120)
L = {}
MODE = {}
def txt(lang):
    if lang == 'ru':
        return {'ch':"Privet! Viberi yazik:",'hi':"Privet! Ya Zarubej Bot\n\nYa umeyu:\nInstagram - video\nYouTube - video\nTikTok - video\nPinterest - video\nMuzika - naydu pesnyu",'b1':"【entity-Instagram¦canonical_name=Instagram】",'b2':"YouTube",'b3':"TikTok",'b4':"Pinterest",'b5':"Muzika",'b6':"Yazik",'t1':"Otprav ssilku 【entity-Instagram¦canonical_name=Instagram】",'t2':"Otprav ssilku YouTube",'t3':"Otprav ssilku TikTok",'t4':"Otprav ssilku Pinterest",'t5':"Napishi nazvanie muziki",'bk':"Nazad",'wait':"Skachivayu, podojdi..."}
    if lang == 'en':
        return {'ch':"Hello! Choose:",'hi':"Hello! I am Zarubej Bot\n\nI can:\nInstagram - video\nYouTube - video\nTikTok - video\nPinterest - video\nMusic - find song",'b1':"【entity-Instagram¦canonical_name=Instagram】",'b2':"YouTube",'b3':"TikTok",'b4':"Pinterest",'b5':"Music",'b6':"Language",'t1':"Send 【entity-Instagram¦canonical_name=Instagram】 link",'t2':"Send YouTube link",'t3':"Send TikTok link",'t4':"Send Pinterest link",'t5':"Write music name",'bk':"Back",'wait':"Downloading, wait..."}
    return {'ch':"Salom! Tilni tanla:",'hi':"Salom! Men Zarubej Botman\n\nMen bularni qila olaman:\nInstagram - video yuklayman\nYouTube - video yuklayman\nTikTok - video yuklayman\nPinterest - video yuklayman\nMusiqa - topib beraman",'b1':"【entity-Instagram¦canonical_name=Instagram】",'b2':"YouTube",'b3':"TikTok",'b4':"Pinterest",'b5':"Musiqa",'b6':"Til",'t1':"【entity-Instagram¦canonical_name=Instagram】 link yubor",'t2':"YouTube link yubor",'t3':"TikTok link yubor",'t4':"Pinterest link yubor",'t5':"Musiqa nomini yoz",'bk':"Orqaga",'wait':"Yuklayapman, biroz kut..."}
def lang_kb():
    kb=M()
    kb.add(B("Uzbek",callback_data="lang_uz"),B("Rus",callback_data="lang_ru"),B("English",callback_data="lang_en"))
    return kb
def menu_kb(lang):
    t=txt(lang)
    kb=M()
    kb.add(B(t['b1'],callback_data="m1"))
    kb.add(B(t['b2'],callback_data="m2"))
    kb.add(B(t['b3'],callback_data="m3"))
    kb.add(B(t['b4'],callback_data="m4"))
    kb.add(B(t['b5'],callback_data="m5"))
    kb.add(B(t['b6'],callback_data="m6"))
    return kb
def back_kb(lang):
    t=txt(lang)
    kb=M()
    kb.add(B(t['bk'],callback_data="back"))
    return kb
@bot.message_handler(commands=['start'])
def start(m):
    bot.send_message(m.chat.id,txt('uz')['ch'],reply_markup=lang_kb())
@bot.callback_query_handler(func=lambda c: c.data.startswith("lang_"))
def setlang(c):
    lang=c.data.split("_")[1]
    L[c.from_user.id]=lang
    t=txt(lang)
    bot.edit_message_text(t['hi'],c.message.chat.id,c.message.message_id,reply_markup=menu_kb(lang))
@bot.callback_query_handler(func=lambda c: c.data=="m6")
def chlang(c):
    bot.edit_message_text(txt('uz')['ch'],c.message.chat.id,c.message.message_id,reply_markup=lang_kb())
@bot.callback_query_handler(func=lambda c: c.data=="back")
def back(c):
    lang=L.get(c.from_user.id,'uz')
    t=txt(lang)
    bot.edit_message_text(t['hi'],c.message.chat.id,c.message.message_id,reply_markup=menu_kb(lang))
@bot.callback_query_handler(func=lambda c: c.data.startswith("m"))
def menu(c):
    lang=L.get(c.from_user.id,'uz')
    t=txt(lang)
    if c.data=="m1":
        MODE[c.from_user.id]="insta"
        s=t['t1']
    elif c.data=="m2":
        MODE[c.from_user.id]="youtube"
        s=t['t2']
    elif c.data=="m3":
        MODE[c.from_user.id]="tiktok"
        s=t['t3']
    elif c.data=="m4":
        MODE[c.from_user.id]="pinterest"
        s=t['t4']
    elif c.data=="m5":
        MODE[c.from_user.id]="music"
        s=t['t5']
    else:
        return
    bot.edit_message_text(s,c.message.chat.id,c.message.message_id,reply_markup=back_kb(lang))
@bot.message_handler(func=lambda m: True)
def allm(m):
    uid=m.from_user.id
    lang=L.get(uid,'uz')
    t=txt(lang)
    text=(m.text or "").strip()
    if text.startswith("/"):
        bot.send_message(m.chat.id,t['hi'],reply_markup=menu_kb(lang))
        return
    mode=MODE.get(uid,"insta")
    bot.send_message(m.chat.id,t['wait'])
    try:
        if mode=="music":
            cmd=["yt-dlp","-f","bestaudio[ext=m4a]","--audio-quality","9","-o","song.%(ext)s","ytsearch1:"+text]
        else:
            cmd=["yt-dlp","-f","mp4","-o","video.%(ext)s",text]
        subprocess.run(cmd,timeout=120)
        for f in os.listdir("."):
            if f.startswith("song.") or f.startswith("video."):
                with open(f,"rb") as file:
                    if f.startswith("song."):
                        bot.send_audio(m.chat.id,file,caption=text)
                    else:
                        bot.send_video(m.chat.id,file,caption="Tayyor!")
                os.remove(f)
                return
        bot.send_message(m.chat.id,"Topilmadi")
    except Exception as e:
        bot.send_message(m.chat.id,f"Xatolik: {e}")
        print("XATOLIK:",e)
print("Bot ishga tushdi...")
while True:
    try:
        bot.polling(none_stop=True,timeout=60)
    except Exception as e:
        print("Qayta ulanaman...",e)
        time.sleep(5)
