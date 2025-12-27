from config import TOKEN
from main import Car
import telebot
import random
bot = telebot.TeleBot(TOKEN)


# Handle '/start' and '/help'
@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, """\
Hi there, I am EchoBot.
I am here to echo your kind words back to you. Just say anything nice and I'll say the exact same thing to you!\
""")

facts = [
    "Земля — единственная планета солнечной системы, которую не назвали в честь бога.",
    "В Антарктиде существует единственная река — Оникс, она течет всего 60 дней в году.",
    "Одним из древнейших насекомых нашей планеты является обычная муха",
    "Ежедневно жители США съедают 18 гектаров пиццы.",
    "Самое короткое расстояние от России до Америки — 4 км."
]

@bot.message_handler(commands=['fact'])
def create_car(message):
    bot.reply_to(message, random.choice(facts))


@bot.message_handler(commands=['car'])
def create_car(message):
    car=Car()
    bot.reply_to(message, "Ваш автомобиль создан: " + car.info())

# Handle all other messages with content_type 'text' (content_types defaults to ['text'])
@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, message.text)


bot.infinity_polling()