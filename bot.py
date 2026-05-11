# ==================================================
#   👑 Queen Malika Iraqi Telegram Bot
#   بوت ملكة العراقية المتكامل
# ==================================================

import os
import json
import random
import logging

from telegram import (
    Update,
    ChatPermissions
)

from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# ==================================================
# معلومات البوت
# ==================================================

TOKEN = os.getenv("7278726260:AAGQR3-6TMrQB11RB0DzvwtnRHqSG_YAUyk")   # لا تعدلها
OWNER_ID = 7291322594        # حط ايديك هنا
BOT_NAME = "ملكة"

# ==================================================
# ملفات
# ==================================================

USERS_FILE = "users.json"

# ==================================================
# لوق
# ==================================================

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

logger = logging.getLogger(__name__)

# ==================================================
# تحميل البيانات
# ==================================================

def load_data():

    if os.path.exists(USERS_FILE):

        with open(USERS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)

    return {}

def save_data(data):

    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

users = load_data()

# ==================================================
# إنشاء مستخدم
# ==================================================

def get_user(user_id):

    user_id = str(user_id)

    if user_id not in users:

        users[user_id] = {
            "balance": 1000,
            "level": 1,
            "exp": 0,
            "wins": 0,
            "losses": 0,
            "warns": 0
        }

        save_data(users)

    return users[user_id]

# ==================================================
# إضافة خبرة
# ==================================================

def add_exp(user_id, amount):

    user = get_user(user_id)

    user["exp"] += amount

    need = user["level"] * 100

    if user["exp"] >= need:
        user["exp"] = 0
        user["level"] += 1

    save_data(users)

# ==================================================
# الردود العراقية
# ==================================================

IRAQI_REPLIES = {

    "هلو": "هلاوو نورت/ي ❤️",
    "شلونك": "تمام دامكم بخير 😌",
    "بوت": f"اني {BOT_NAME} تاج راسكم 👑",
    "وينك": "يمكم حبايب 😹",
    "ضوجه": "تعالوا نلعب ونونس 😹",
    "احبك": "فديتكم ❤️",
    "باي": "الله وياكم 🌹",
    "كفو": "كفوو والله 🔥",
    "زاحف": "وينها البنية 😹",
    "صباح": "صباح الورد 🌞",
    "مساء": "مساء العافية 🌙",
    "شلون الجو": "حار مثل قلوبكم ❤️‍🔥",
    "ميت": "الله يرحمه 🌚",
    "ملكة": "هاا حبايبي 😌👑",
    "احبج": "اموت عليكم ❤️",
}

# ==================================================
# START
# ==================================================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user = update.effective_user

    text = f"""
👑 اهلاً {user.first_name}

اني بوت {BOT_NAME} العراقية

━━━━━━━━━━
🎮 /games
💰 /رصيد
📊 /مستواي
🆔 /ايدي
🎲 /نرد
❤️ /حب
🏓 /ping
🛠 /help
━━━━━━━━━━
"""

    await update.message.reply_text(text)

# ==================================================
# HELP
# ==================================================

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = f"""
👑 اوامر بوت {BOT_NAME}

━━━━━━━━━━

🎮 الألعاب
/نرد
/حب

💰 البنك
/رصيد

📊 المستوى
/مستواي

👮 الإدارة
/قفل
/فتح
/طرد
/تحذير

📌 أخرى
/ايدي
/ping

━━━━━━━━━━
"""

    await update.message.reply_text(text)

# ==================================================
# رصيد
# ==================================================

async def balance(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user = get_user(update.effective_user.id)

    await update.message.reply_text(
        f"💰 رصيدك:\n{user['balance']} دينار"
    )

# ==================================================
# مستوى
# ==================================================

async def level(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user = get_user(update.effective_user.id)

    text = f"""
📊 معلوماتك

⭐ المستوى: {user['level']}
✨ الخبرة: {user['exp']}
🏆 الفوز: {user['wins']}
💔 الخسارة: {user['losses']}
"""

    await update.message.reply_text(text)

# ==================================================
# ايدي
# ==================================================

async def myid(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        f"🆔 ايديك:\n{update.effective_user.id}"
    )

# ==================================================
# حب
# ==================================================

async def love(update: Update, context: ContextTypes.DEFAULT_TYPE):

    percent = random.randint(1, 100)

    await update.message.reply_text(
        f"❤️ نسبة الحب:\n{percent}%"
    )

# ==================================================
# نرد
# ==================================================

async def dice(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user = get_user(update.effective_user.id)

    me = random.randint(1, 6)
    bot = random.randint(1, 6)

    if me > bot:

        user["balance"] += 200
        user["wins"] += 1

        result = "🎉 فزت وربحت 200"

    elif me < bot:

        user["balance"] -= 100
        user["losses"] += 1

        result = "💔 خسرت 100"

    else:

        result = "🤝 تعادل"

    save_data(users)

    await update.message.reply_text(
f"""
🎲 انت: {me}
🤖 ملكة: {bot}

{result}
"""
    )

# ==================================================
# Ping
# ==================================================

async def ping(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "🏓 البوت سريع جدًا"
    )

# ==================================================
# قفل
# ==================================================

async def lock(update: Update, context: ContextTypes.DEFAULT_TYPE):

    try:

        await context.bot.set_chat_permissions(
            update.effective_chat.id,
            ChatPermissions(
                can_send_messages=False
            )
        )

        await update.message.reply_text(
            "🔒 تم قفل المجموعة"
        )

    except:

        await update.message.reply_text(
            "🚫 ما عندي صلاحية"
        )

# ==================================================
# فتح
# ==================================================

async def unlock(update: Update, context: ContextTypes.DEFAULT_TYPE):

    try:

        await context.bot.set_chat_permissions(
            update.effective_chat.id,
            ChatPermissions(
                can_send_messages=True
            )
        )

        await update.message.reply_text(
            "🔓 تم فتح المجموعة"
        )

    except:

        await update.message.reply_text(
            "🚫 ما عندي صلاحية"
        )

# ==================================================
# طرد
# ==================================================

async def kick(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not update.message.reply_to_message:
        return

    user = update.message.reply_to_message.from_user

    try:

        await context.bot.ban_chat_member(
            update.effective_chat.id,
            user.id
        )

        await update.message.reply_text(
            f"🚫 تم طرد {user.first_name}"
        )

    except:

        await update.message.reply_text(
            "🚫 ما اكدر اطرده"
        )

# ==================================================
# تحذير
# ==================================================

async def warn(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not update.message.reply_to_message:
        return

    user = update.message.reply_to_message.from_user

    target = get_user(user.id)

    target["warns"] += 1

    save_data(users)

    await update.message.reply_text(
        f"⚠️ تحذير {target['warns']}/3"
    )

# ==================================================
# الردود
# ==================================================

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text.lower()

    for word, reply in IRAQI_REPLIES.items():

        if word in text:

            await update.message.reply_text(reply)

            add_exp(update.effective_user.id, 2)

            break

# ==================================================
# تشغيل
# ==================================================

def main():

    app = Application.builder().token(TOKEN).build()

    # أوامر
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("رصيد", balance))
    app.add_handler(CommandHandler("مستواي", level))
    app.add_handler(CommandHandler("ايدي", myid))
    app.add_handler(CommandHandler("حب", love))
    app.add_handler(CommandHandler("نرد", dice))
    app.add_handler(CommandHandler("ping", ping))

    # إدارة
    app.add_handler(CommandHandler("قفل", lock))
    app.add_handler(CommandHandler("فتح", unlock))
    app.add_handler(CommandHandler("طرد", kick))
    app.add_handler(CommandHandler("تحذير", warn))

    # ردود
    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            auto_reply
        )
    )

    logger.info(f"👑 {BOT_NAME} شغالة")

    app.run_polling()

# ==================================================
# تشغيل مباشر
# ==================================================

if __name__ == "__main__":
    main()
