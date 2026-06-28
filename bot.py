import telebot
from telebot import types

TOKEN = '8970448023:AAFJSJFN1VMceEATlCzWsD0Lwby9a8vNrBI'

bot = telebot.TeleBot(TOKEN)

WOMEN_SIZES = """
👚 *ЖЕНСКИЕ РАЗМЕРЫ*

РАЗМЕР | ГРУДЬ | ТАЛИЯ | БЁДРА
  XS   |  80-84 | 60-64 | 88-92
  S    |  84-88 | 64-68 | 92-96
  M    |  88-92 | 68-72 | 96-100
  L    |  92-96 | 72-76 | 100-104
  XL   | 96-100 | 76-80 | 104-108
"""

MEN_SIZES = """
👔 *МУЖСКИЕ РАЗМЕРЫ*

РАЗМЕР | ГРУДЬ | ТАЛИЯ
  S    |  88-92 | 74-78
  M    |  92-96 | 78-82
  L    |  96-100| 82-86
  XL   | 100-104| 86-90
  XXL  | 104-108| 90-94
"""

KIDS_SIZES = """
🧒 *ДЕТСКИЕ РАЗМЕРЫ*

ВОЗРАСТ | РОСТ | ГРУДЬ | ТАЛИЯ
  1-2   | 86-92 |  52   |  50
  3-4   | 98-104|  56   |  52
  5-6   | 110-116| 60   |  54
  7-8   | 122-128| 64   |  58
  9-10  | 134-140| 68   |  62
"""

@bot.message_handler(commands=['start'])
def start_message(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(
        types.KeyboardButton('👚 Женская одежда'),
        types.KeyboardButton('👔 Мужская одежда'),
        types.KeyboardButton('🧒 Детская одежда')
    )
    bot.send_message(
        message.chat.id,
        '👋 Привет! Я бот-шпаргалка для швеи.\n\nВыбери категорию размеров:',
        reply_markup=markup
    )

@bot.message_handler(content_types=['text'])
def handle_text(message):
    if message.text == '👚 Женская одежда':
        bot.send_message(message.chat.id, WOMEN_SIZES, parse_mode='Markdown')
    elif message.text == '👔 Мужская одежда':
        bot.send_message(message.chat.id, MEN_SIZES, parse_mode='Markdown')
    elif message.text == '🧒 Детская одежда':
        bot.send_message(message.chat.id, KIDS_SIZES, parse_mode='Markdown')
    else:
        bot.send_message(
            message.chat.id,
            'Я понимаю только команды из меню. Нажми на одну из кнопок! 👆'
        )

print('Бот запущен!')
bot.polling(none_stop=True)
