from  telebot.types import InlineKeyboardMarkup, InlineKeyboardButton


def menu():
    markup = InlineKeyboardMarkup()
    batn1 = InlineKeyboardButton("📚 maktab darsliklari", callback_data="maktab_darsliklari")
    batn2 = InlineKeyboardButton("🌐 IT course", callback_data="IT_course")
    batn3 = InlineKeyboardButton("🧠 IELTS course", callback_data="IELTS_course")
    markup.add(batn1, batn2, batn3,)
    return markup

def maktab_darsliklari_tugmalari():
    markup = InlineKeyboardMarkup(row_width=1)
    for i in range(1,5):
        batn = InlineKeyboardButton(f"📚 {i}-sinf darsliklari", callback_data=f"sinf_darsliklari|{i}")
        markup.add(batn)

    back = InlineKeyboardButton("Go Back", callback_data="Go_Back")
    markup.add(back)
    return markup

def it_course_tugmalari():
    markup = InlineKeyboardMarkup(row_width=1)
    batn1 = InlineKeyboardButton("👨‍💻 Python", callback_data="👨‍💻 python")
    batn2 = InlineKeyboardButton("📲 frontend", callback_data="fronted")
    batn3 = InlineKeyboardButton("💻 beckend", callback_data="backend")
    markup.add(batn1,batn2, batn3)
    back = InlineKeyboardButton("Go Back", callback_data="Go_Back")
    markup.add(back)
    return markup

def ielts_course_tugmalari():
    markup = InlineKeyboardMarkup(row_width=1)
    batn1 = InlineKeyboardButton("🧏‍♀️ Listening", callback_data="listening")
    batn2 = InlineKeyboardButton("📖 Reading", callback_data="reading")
    batn3 = InlineKeyboardButton("✍️ Writing", callback_data="writing")
    batn4 = InlineKeyboardButton("🗣️ Speaking", callback_data="speaking")
    markup.add(batn1, batn2, batn3, batn4)
    back = InlineKeyboardButton("Go Back", callback_data="Go_Back")
    markup.add(back)
    return markup


