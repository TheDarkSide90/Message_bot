import telebot
import sqlite3
from datetime import datetime

BOT_TOKEN = 'input_token'

bot = telebot.TeleBot(BOT_TOKEN)

conn = sqlite3.connect("saved_messages.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    username TEXT,
    message_text TEXT,
    message_type TEXT,
    date TEXT
)
""")
conn.commit()


@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, """Привет, Я Message_ListenBot.
Я записываю в базу данных сообщения, которые ты мне прислал в чат""")


@bot.message_handler(content_types=[
    'text',
    'photo',
    'video',
    'document',
    'audio',
    'voice',
    'sticker'
])
def handle_message(message):
    user_id = message.from_user.id
    username = message.from_user.username
    date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    text = message.text
    message_type = message.content_type
    cursor.execute("""
    INSERT INTO messages(
    user_id,
    username,
    message_text,
    message_type,
    date
    ) VALUES (?, ?, ?, ?, ?)
    """, (
        user_id,
        username,
        text,
        message_type,
        date
    ))

    conn.commit()

    bot.reply_to(message, """Спасибо, я сохранил твоё сообщение 
в мою базу данных""")


print('Бот запущен')

bot.infinity_polling()
