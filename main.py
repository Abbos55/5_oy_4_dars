from telebot import TeleBot
from telebot.types import Message, CallbackQuery
from buttons import menu, maktab_darsliklari_tugmalari, it_course_tugmalari, ielts_course_tugmalari
bot = TeleBot('8851791556:AAF96MLvZf8ZuKBawbwN27N4dFX7-g5W7AM')

data = {
    "1": "https://t.me/abbosbek_rasimlar/3",
    "2": "https://t.me/abbosbek_rasimlar/4",
    "3": "https://t.me/abbosbek_rasimlar/5",
    "4": "https://t.me/abbosbek_rasimlar/6"
}

@bot.message_handler(commands=['start'])
def start(message: Message):
    chat_id = message.chat.id
    full_name = message.from_user.full_name
    bot.send_message(chat_id, f"Xush kelibsiz! {full_name}", reply_markup=menu())

@bot.callback_query_handler(func = lambda call: call.data == 'maktab_darsliklari')
def reaction_to_maktab_darsliklari(call: CallbackQuery):
    chat_id = call.message.chat.id
    bot.answer_callback_query(
        call.id,
        "Tugma bosildi!"

    )
    bot.edit_message_text(
        "Siz maktab darsliklarini ko'rmoqchisiz!",
        chat_id,
        call.message.message_id,
        reply_markup=maktab_darsliklari_tugmalari()

    )

@bot.callback_query_handler(func=lambda call: call.data == "IT_course")
def reaction_it_course_tugmalari(call: CallbackQuery):
    chat_id = call.message.chat.id

    bot.edit_message_text(
        "Siz IT Course ni ko'rmoqchisiz",
        chat_id,
        call.message.message_id,
        reply_markup=it_course_tugmalari()
    )

@bot.callback_query_handler(func=lambda call: call.data == "IELTS_course")
def reaction_ielts_course_tugmalari(call: CallbackQuery):
    chat_id = call.message.chat.id
    bot.edit_message_text(
        "Siz IELTS Course ni kormoqchisiz",
        chat_id,
        call.message.message_id,
        reply_markup=ielts_course_tugmalari()
    )

@bot.callback_query_handler(func=lambda call: "sinf_darsliklari|" in call.data)
def reaction_to_sinf_darsliklari(call: CallbackQuery):
    chat_id = call.message.chat.id
    sinf = call.data.split('|')[-1]
    bot.send_photo(chat_id, data[sinf])

@bot.callback_query_handler(func=lambda call: call.data =="Go_Back")
def reaction_to_go_back(call: CallbackQuery):
    chat_id = call.message.chat.id
    bot.edit_message_text("Asosiy sahifa !", chat_id,
                          message_id=call.message.message_id,
                          reply_markup=menu())

bot.infinity_polling()
