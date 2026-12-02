from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, BotCommand
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes
import random

TOKEN = "9029267370:AAHKv7DZNj9H1cCiTEZYjjqj2SNd2i_G3hs"

WELCOME = """☠️🔥 أهلاً بيك في بوت مافيا المرعب 🔥☠️

أهلاً بيك في عصابة الحماية...
هنا هتبقى مرعب لأي نصاب يحاول يقرب منك 👊

دوس على زرار القائمة اللي تحت 👇
واختار القسم اللي عايز تبدأ منه يا بطل."""

RULES = """☠️📜 قوانين مافيا المرعب 📜☠️

1- البوت للحماية والتعلم بس
2- ممنوع تبعت لينكات نصب
3- ممنوع تشتم
4- اللي يلتزم هياخد نقط ورتب"""

def main_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("☠️ قوانين المافيا", callback_data="rules")],
        [InlineKeyboardButton("🐍 أكاديمية بايثون المرعبة", callback_data="python")],
        [InlineKeyboardButton("🛡️ الأمن السيبراني", callback_data="cyber")],
        [InlineKeyboardButton("🕶️ المجال - من الصفر للأسطورة", callback_data="field")],
        [InlineKeyboardButton("🔗 كشف الروابط المزورة", callback_data="links")],
        [InlineKeyboardButton("📱 حماية الهاتف", callback_data="phone")],
        [InlineKeyboardButton("💻 حماية الكمبيوتر", callback_data="pc")],
        [InlineKeyboardButton("🌐 حماية الواي فاي", callback_data="wifi")],
        [InlineKeyboardButton("🧠 اختبار المافيا", callback_data="quiz_menu")],
        [InlineKeyboardButton("🎯 تحديات المافيا", callback_data="challenge")],
        [InlineKeyboardButton("📚 مصطلح اليوم", callback_data="term")],
        [InlineKeyboardButton("💡 نصيحة اليوم", callback_data="tip")],
        [InlineKeyboardButton("😱 قصص نصب حقيقية", callback_data="stories")],
        [InlineKeyboardButton("❓ أسئلة وأجوبة", callback_data="faq")],
        [InlineKeyboardButton("🧰 أدوات الحماية", callback_data="tools")],
        [InlineKeyboardButton("🎓 كورسات مجانية", callback_data="courses")],
        [InlineKeyboardButton("🏆 رتبتي", callback_data="my_rank")],
    ])

def back_home():
    return InlineKeyboardMarkup([[InlineKeyboardButton("🏠 رجوع للعرين", callback_data="home")]])

def python_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📘 1- الطباعة", callback_data="py1")],
        [InlineKeyboardButton("📗 2- المتغيرات", callback_data="py2")],
        [InlineKeyboardButton("📙 3- الحساب", callback_data="py3")],
        [InlineKeyboardButton("📕 4- الشروط if", callback_data="py4")],
        [InlineKeyboardButton("📓 5- التكرار", callback_data="py5")],
        [InlineKeyboardButton("📔 6- القوائم", callback_data="py6")],
        [InlineKeyboardButton("📒 7- الدوال", callback_data="py7")],
        [InlineKeyboardButton("🔐 8- مشروع: فاحص باسورد", callback_data="py8")],
        [InlineKeyboardButton("🛡️ 9- مشروع: كاشف لينك", callback_data="py9")],
        [InlineKeyboardButton("🤖 10- مشروع: بوت صغير", callback_data="py10")],
        [InlineKeyboardButton("🔥 11- مشروع: مولد باسورد", callback_data="py11")],
        [InlineKeyboardButton("⬅️ رجوع", callback_data="home")]
    ])

def cyber_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🎯 1- يعني ايه هكر اخلاقي؟", callback_data="cy1")],
        [InlineKeyboardButton("🎭 2- حيل النصابين", callback_data="cy2")],
        [InlineKeyboardButton("🔑 3- الباسورد القوي", callback_data="cy3")],
        [InlineKeyboardButton("🛡️ 4- التحقق بخطوتين", callback_data="cy4")],
        [InlineKeyboardButton("📡 5- اساسيات الشبكات", callback_data="cy5")],
        [InlineKeyboardButton("🐧 6- اساسيات لينكس", callback_data="cy6")],
        [InlineKeyboardButton("🦠 7- الفيروسات والفدية", callback_data="cy7")],
        [InlineKeyboardButton("👻 8- ازاي النصاب بيضحك عليك؟", callback_data="cy8")],
        [InlineKeyboardButton("🕵️ 9- اعرف ان حسابك اتسرق؟", callback_data="cy9")],
        [InlineKeyboardButton("💼 10- اشتغل في المجال؟", callback_data="cy10")],
        [InlineKeyboardButton("⬅️ رجوع", callback_data="home")]
    ])

def field_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🗺️ خارطة طريق المجال", callback_data="field_roadmap")],
        [InlineKeyboardButton("💼 وظايف ومرتبات", callback_data="field_jobs")],
        [InlineKeyboardButton("🎓 الشهادات", callback_data="field_certs")],
        [InlineKeyboardButton("🧰 أدوات المجال", callback_data="field_tools")],
        [InlineKeyboardButton("🐧 لينكس للمجال", callback_data="field_linux")],
        [InlineKeyboardButton("🌐 شبكات للمجال", callback_data="field_network")],
        [InlineKeyboardButton("🔥 مواقع تدريب قانونية", callback_data="field_sites")],
        [InlineKeyboardButton("📅 خطة 90 يوم", callback_data="field_90")],
        [InlineKeyboardButton("📅 خطة 30 يوم", callback_data="field_30")],
        [InlineKeyboardButton("📅 خطة 7 ايام", callback_data="field_7")],
        [InlineKeyboardButton("⬅️ رجوع", callback_data="home")]
    ])

def phone_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("💚 حماية واتساب", callback_data="wa")],
        [InlineKeyboardButton("💙 حماية فيسبوك", callback_data="fb")],
        [InlineKeyboardButton("💜 حماية انستجرام", callback_data="insta")],
        [InlineKeyboardButton("❤️ حماية جيميل", callback_data="gmail")],
        [InlineKeyboardButton("🖤 حماية تيك توك", callback_data="tiktok")],
        [InlineKeyboardButton("💛 حماية تلجرام", callback_data="tg")],
        [InlineKeyboardButton("💳 حماية البنوك", callback_data="bank")],
        [InlineKeyboardButton("⬅️ رجوع", callback_data="home")]
    ])

def pc_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🪟 حماية ويندوز", callback_data="win")],
        [InlineKeyboardButton("🌐 حماية المتصفح", callback_data="browser")],
        [InlineKeyboardButton("💾 النسخ الاحتياطي", callback_data="backup")],
        [InlineKeyboardButton("🔑 مدير الباسوردات", callback_data="passman")],
        [InlineKeyboardButton("⬅️ رجوع", callback_data="home")]
    ])

def wifi_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📶 خطر الواي فاي العام", callback_data="wifi_danger")],
        [InlineKeyboardButton("🏠 حماية راوتر البيت", callback_data="router")],
        [InlineKeyboardButton("🛡️ يعني ايه VPN؟", callback_data="vpn")],
        [InlineKeyboardButton("📵 حماية اطفالك", callback_data="kids")],
        [InlineKeyboardButton("⬅️ رجوع", callback_data="home")]
    ])

def faq_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("❓ يعني ايه فيشينج؟", callback_data="faq1")],
        [InlineKeyboardButton("❓ ازاي احمي واتسابي؟", callback_data="faq2")],
        [InlineKeyboardButton("❓ حد سرق حسابي اعمل ايه؟", callback_data="faq3")],
        [InlineKeyboardButton("❓ ازاي اعرف اللينك نصب؟", callback_data="faq4")],
        [InlineKeyboardButton("❓ ابدأ منين في المجال؟", callback_data="faq5")],
        [InlineKeyboardButton("⬅️ رجوع", callback_data="home")]
    ])

PYTHON_LESSONS = {
    "py1": "📘 الطباعة\n\nprint('مرحبا يا مافيا')",
    "py2": "📗 المتغيرات\n\nname = 'مافيا'\nage = 16\nprint(name)",
    "py3": "📙 الحساب\n\nx = 10\ny = 5\nprint(x + y)",
    "py4": "📕 الشروط if\n\npassword = '123'\nif password == '123':\n    print('ضعيف')",
    "py5": "📓 التكرار\n\nfor i in range(5):\n    print('انا مافيا', i)",
    "py6": "📔 القوائم\n\nmy_list = ['مافيا', 'عمر']\nprint(my_list[0])",
    "py7": "📒 الدوال\n\ndef hello(name):\n    print('اهلا', name)\nhello('مافيا')",
    "py8": "🔐 مشروع: فاحص باسورد\n\npassword = input('اكتب باسورد: ')\nif len(password) < 8:\n    print('ضعيف جدا')\nelse:\n    print('قوي')",
    "py9": "🛡️ مشروع: كاشف لينك نصاب\n\nlink = input('حط اللينك: ')\nif 'free' in link:\n    print('نصب!')",
    "py10": "🤖 مشروع: بوت صغير\n\nwhile True:\n    msg = input('انت: ')\n    if msg == 'اهلا':\n        print('البوت: اهلا يا مافيا')",
    "py11": "🔥 مشروع: مولد باسورد\n\nimport random, string\nchars = string.ascii_letters + string.digits + '!@#$'\nprint(''.join(random.choice(chars) for i in range(16)))",
}

CYBER_LESSONS = {
    "cy1": "🎯 هكر اخلاقي = بيحمي الشركات وبياخد فلوس قانوني",
    "cy2": "🎭 حيل النصابين: حسابك هيتقفل، انا من البنك، كسبت ايفون - كلها نصب",
    "cy3": "🔑 الباسورد القوي لازم 12 حرف، كابيتال وسمول وارقام ورموز",
    "cy4": "🛡️ التحقق بخطوتين هينقذك لو حد عرف باسوردك",
    "cy5": "📡 شبكات: IP عنوان جهازك، DNS بيحول اسم الموقع لعنوان",
    "cy6": "🐧 لينكس: ls - cd - pwd - mkdir",
    "cy7": "🦠 الفيروسات بتيجي من APK من بره المتجر ولينك غريب",
    "cy8": "👻 النصاب بيستعجلك وبيخوفك وبيطمعك",
    "cy9": "🕵️ حسابك اتسرق؟ غير الباسورد وفعل التحقق بخطوتين",
    "cy10": "💼 وظايف المجال: محلل امن، مختبر اختراق اخلاقي",
}

TERMS_LIST = [("فيشينج","لينك مزور شبه الحقيقي"),("تحقق بخطوتين","حماية تانية حتى لو حد عرف باسوردك"),("VPN","بيشفر اتصالك")]
QUIZ_DATA = [("لو وصلك لينك كسبت ايفون تعمل ايه؟\n1- ادوس\n2- اتجاهله","2"),("ايه الباسورد الاقوى؟\n1- ahmed123\n2- Ah#2026$Med!Xy","2")]
CHALLENGES_LIST = ["تحدي: دي رسالة نصب ولا حقيقية؟ حسابك هيتقفل دوس هنا"]
TIPS_LIST = ["فعل التحقق بخطوتين دلوقتي حالا","متدوسش على اي لينك من رقم غريب"]
STORIES_LIST = ["😱 قصة: احمد داس على لينك كسبت 5000 جنيه ومحفظته اتسرقت"]

user_points = {}
def get_rank(p):
    if p < 20: return "عضو جديد 🐣"
    if p < 50: return "جندي مافيا 💪"
    if p < 100: return "حامي المافيا 🛡️"
    if p < 200: return "زعيم مافيا 👑"
    return "أسطورة المافيا 🔥☠️"

async def set_bot_menu(app):
    commands = [BotCommand("start","☠️ ادخل عرين المافيا"),BotCommand("rules","📜 قوانين المافيا"),BotCommand("python","🐍 أكاديمية بايثون"),BotCommand("cyber","🛡️ الأمن السيبراني"),BotCommand("field","🕶️ المجال من الصفر"),BotCommand("links","🔗 كشف الروابط"),BotCommand("phone","📱 حماية الهاتف"),BotCommand("pc","💻 حماية الكمبيوتر"),BotCommand("wifi","🌐 حماية الواي فاي"),BotCommand("quiz","🧠 اختبار المافيا"),BotCommand("rank","🏆 رتبتي"),BotCommand("term","📚 مصطلح اليوم")]
    await app.bot.set_my_commands(commands)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(WELCOME, reply_markup=main_menu())
    await update.message.reply_text(RULES)

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    data = q.data
    uid = q.from_user.id
    if data == "home":
        await q.edit_message_text(WELCOME, reply_markup=main_menu()); return
    if data == "rules":
        await q.edit_message_text(RULES, reply_markup=back_home()); return
    if data == "python":
        await q.edit_message_text("🐍 أكاديمية بايثون:", reply_markup=python_menu()); return
    if data == "cyber":
        await q.edit_message_text("🛡️ الأمن السيبراني:", reply_markup=cyber_menu()); return
    if data == "field":
        await q.edit_message_text("🕶️ المجال:", reply_markup=field_menu()); return
    if data == "phone":
        await q.edit_message_text("📱 حماية الهاتف:", reply_markup=phone_menu()); return
    if data == "pc":
        await q.edit_message_text("💻 حماية الكمبيوتر:", reply_markup=pc_menu()); return
    if data == "wifi":
        await q.edit_message_text("🌐 حماية الواي فاي:", reply_markup=wifi_menu()); return
    if data == "faq":
        await q.edit_message_text("❓ أسئلة وأجوبة:", reply_markup=faq_menu()); return
    if data == "links":
        await q.edit_message_text("🔗 ابعت أي لينك شاكك فيه وانا هفحصهولك.", reply_markup=back_home()); return
    if data == "quiz_menu":
        await q.edit_message_text("🧠 اختبار المافيا - كل سؤال صح = 10 نقط", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🎯 ابدأ", callback_data="quiz_start")],[InlineKeyboardButton("🏠 رجوع", callback_data="home")]])); return
    if data == "quiz_start":
        qq = random.choice(QUIZ_DATA)
        context.user_data['current_quiz'] = qq
        await q.edit_message_text(f"🎯 سؤال:\n\n{qq[0]}\n\nرد برقم 1 او 2", reply_markup=back_home()); return
    if data == "term":
        t, d = random.choice(TERMS_LIST)
        await q.edit_message_text(f"📚 {t}\n\n{d}", reply_markup=back_home()); return
    if data == "tip":
        t = random.choice(TIPS_LIST)
        await q.edit_message_text(f"💡 نصيحة اليوم:\n\n{t}", reply_markup=back_home()); return
    if data == "stories":
        s = random.choice(STORIES_LIST)
        await q.edit_message_text(s, reply_markup=back_home()); return
    if data == "challenge":
        c = random.choice(CHALLENGES_LIST)
        await q.edit_message_text(f"🎯 تحدي:\n\n{c}", reply_markup=back_home()); return
    if data == "my_rank":
        p = user_points.get(uid, 0)
        await q.edit_message_text(f"🏆 نقطك: {p}\nرتبتك: {get_rank(p)}", reply_markup=back_home()); return
    if data == "tools":
        await q.edit_message_text("🧰 أدوات: Bitwarden - Google Authenticator - VirusTotal", reply_markup=back_home()); return
    if data == "courses":
        await q.edit_message_text("🎓 كورسات: TryHackMe - Google Cybersecurity - Elzero", reply_markup=back_home()); return
    if data in PYTHON_LESSONS:
        user_points[uid] = user_points.get(uid, 0) + 10
        await q.edit_message_text(PYTHON_LESSONS[data] + f"\n\n✅ خدت 10 نقط!", reply_markup=back_home()); return
    if data in CYBER_LESSONS:
        user_points[uid] = user_points.get(uid, 0) + 10
        await q.edit_message_text(CYBER_LESSONS[data] + f"\n\n✅ خدت 10 نقط!", reply_markup=back_home()); return
    sections = {
        "wa": "💚 حماية واتساب: فعل التحقق بخطوتين ومتديش الكود لحد",
        "fb": "💙 حماية فيسبوك: فعل التحقق بخطوتين",
        "insta": "💜 حماية انستجرام: فعل التحقق بخطوتين",
        "gmail": "❤️ حماية جيميل: فعل التحقق بخطوتين",
        "tiktok": "🖤 حماية تيك توك: فعل التحقق بخطوتين",
        "tg": "💛 حماية تلجرام: فعل التحقق بخطوتين",
        "bank": "💳 البنك عمره ما بيطلب باسوردك",
        "win": "🪟 حماية ويندوز: فعل Defender وحدث ويندوز",
        "browser": "🌐 حدث المتصفح واتأكد ان الموقع فيه https",
        "backup": "💾 انسخ صورك على جوجل درايف",
        "passman": "🔑 نزل Bitwarden",
        "wifi_danger": "📶 متدخلش حساب بنكي على واي فاي عام",
        "router": "🏠 غير باسورد الراوتر وفعل WPA2",
        "vpn": "🛡️ VPN بيشفر اتصالك",
        "kids": "📵 فعل الرقابة الابوية",
        "faq1": "❓ فيشينج = لينك مزور",
        "faq2": "❓ حماية واتساب = تحقق بخطوتين",
        "faq3": "❓ حسابي اتسرق؟ غير الباسورد فورا",
        "faq4": "❓ اللينك نصب؟ لو فيه حرف متغير وبيستعجلك = نصب",
        "faq5": "❓ ابدأ منين؟ بايثون + شبكات + لينكس",
        "field_roadmap": "🗺️ شهر 1 اساسيات، شهر 2 شبكات، شهر 3 لينكس",
        "field_jobs": "💼 محلل امن، مختبر اختراق اخلاقي",
        "field_certs": "🎓 Google Cybersecurity - Security+",
        "field_tools": "🧰 Nmap - Wireshark - Burp Suite",
        "field_linux": "🐧 ls - cd - pwd",
        "field_network": "🌐 IP - DNS - VPN",
        "field_sites": "🔥 TryHackMe - HackTheBox",
        "field_90": "📅 خطة 90 يوم",
        "field_30": "📅 خطة 30 يوم",
        "field_7": "📅 خطة 7 ايام",
        "link_lesson": "📖 اللينك المزور فيه حرف متغير وبيستعجلك",
    }
    if data in sections:
        await q.edit_message_text(sections[data], reply_markup=back_home()); return

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip().lower()
    uid = update.message.from_user.id
    if 'current_quiz' in context.user_data:
        qq, ans = context.user_data['current_quiz']
        if text in ["1", "2"]:
            if text == ans:
                user_points[uid] = user_points.get(uid, 0) + 10
                await update.message.reply_text(f"✅ صح يا مافيا! نقطك: {user_points[uid]}", reply_markup=main_menu())
            else:
                await update.message.reply_text("❌ غلط، حاول تاني", reply_markup=main_menu())
            del context.user_data['current_quiz']
            return
    if "http" in text or "www." in text or ".com" in text:
        bad = ["free", "win", "gift", "faceb00k", "gooogle"]
        if any(b in text for b in bad):
            await update.message.reply_text("🚨 اللينك ده شكله نصب 99%! متدوسش عليه.")
        else:
            await update.message.reply_text("✅ شكله تمام مبدئيا، بس خلي بالك.")
        return
    await update.message.reply_text("اكتب /start عشان ترجع للعرين 👊☠️", reply_markup=main_menu())

async def cmd_python(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🐍 أكاديمية بايثون:", reply_markup=python_menu())
async def cmd_cyber(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🛡️ الأمن السيبراني:", reply_markup=cyber_menu())
async def cmd_field(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🕶️ المجال:", reply_markup=field_menu())
async def cmd_phone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📱 حماية الهاتف:", reply_markup=phone_menu())
async def cmd_pc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("💻 حماية الكمبيوتر:", reply_markup=pc_menu())
async def cmd_wifi(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🌐 حماية الواي فاي:", reply_markup=wifi_menu())
async def cmd_links(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔗 ابعت اللينك اللي شاكك فيه وانا هفحصهولك.")
async def cmd_quiz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    qq = random.choice(QUIZ_DATA)
    context.user_data['current_quiz'] = qq
    await update.message.reply_text(f"🎯 سؤال:\n\n{qq[0]}\n\nرد برقم 1 او 2")
async def cmd_rank(update: Update, context: ContextTypes.DEFAULT_TYPE):
    p = user_points.get(update.message.from_user.id, 0)
    await update.message.reply_text(f"🏆 نقطك: {p}\nرتبتك: {get_rank(p)}")
async def cmd_term(update: Update, context: ContextTypes.DEFAULT_TYPE):
    t, d = random.choice(TERMS_LIST)
    await update.message.reply_text(f"📚 {t}\n\n{d}")
async def cmd_rules(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(RULES)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("rules", cmd_rules))
    app.add_handler(CommandHandler("python", cmd_python))
    app.add_handler(CommandHandler("cyber", cmd_cyber))
    app.add_handler(CommandHandler("field", cmd_field))
    app.add_handler(CommandHandler("phone", cmd_phone))
    app.add_handler(CommandHandler("pc", cmd_pc))
    app.add_handler(CommandHandler("wifi", cmd_wifi))
    app.add_handler(CommandHandler("links", cmd_links))
    app.add_handler(CommandHandler("quiz", cmd_quiz))
    app.add_handler(CommandHandler("rank", cmd_rank))
    app.add_handler(CommandHandler("term", cmd_term))
    app.add_handler(CallbackQueryHandler(buttons))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.post_init = set_bot_menu
    print("بوت مافيا المرعب شغال ☠️")
    app.run_polling()

if __name__ == "__main__":
    main()
