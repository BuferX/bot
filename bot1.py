import telebot
from telebot import types
import json
import random
import string
from datetime import datetime, timedelta

# Настройки бота
TOKEN = "8497071109:AAFSYSxfWgqug6yuoAVrku7YgKJPdeySAfE"
bot = telebot.TeleBot(TOKEN)

# База данных (в реальном проекте используйте БД)
users_data = {}
promo_codes = {}
items_shop = { "skin_ak47": {"name": "AK-47", "price": 9999, "description": "Эксклюзивный скин AK-47 - 🔄 СКИН БУДЕТ ДОБАВЛЕН"},
    "skin_awp": {"name": "AWP", "price": 9999 ,"description": "Премиум скин AWP - 🔄 СКИН БУДЕТ ДОБАВЛЕН"},
    # "skin_knife": {"name": "Нож", "price": 2500, "description": "Редкий скин ножа - 🔄 СКИН БУДЕТ ДОБАВЛЕН"},
    # "skin_gloves": {"name": "Перчатки Скин", "price": 1500, "description": "Стильные перчатки - 🔄 СКИН БУДЕТ ДОБАВЛЕН"},
    "skin_m4a4": {"name": "M4A4", "price": 9999, "description": "Кастомный скин M4A4 - 🔄 СКИН БУДЕТ ДОБАВЛЕН"},}

# Инициализация пользователя
def init_user(user_id):
    if user_id not in users_data:
        users_data[user_id] = {
            "balance": 0,  # Стартовый баланс
            "inventory": [],
            "used_promos": []
        }

# Генерация промокода
def generate_promo_code(length=8):
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))

# Создание главного меню
def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton('🎮 1-1-BuferX')
    btn2 = types.KeyboardButton('🛍️ Магазин')
    btn3 = types.KeyboardButton('🎫 Промокоды')
    btn4 = types.KeyboardButton('💰 Мой баланс')
    btn5 = types.KeyboardButton('🎁 Мои покупки')
    markup.add(btn1, btn2, btn3, btn4, btn5)
    return markup

# Создание меню магазина
def shop_menu():
    markup = types.InlineKeyboardMarkup(row_width=2)
    for item_id, item in items_shop.items():
        btn = types.InlineKeyboardButton(
            f"{item['name']} - {item['price']} coins",
            callback_data=f"buy_{item_id}"
        )
        markup.add(btn)
    return markup

# Обработчик команды /start
@bot.message_handler(commands=['start'])
def start_command(message):
    user_id = message.from_user.id
    init_user(user_id)
    
    welcome_text = """
🎮 Добро пожаловать в магазин BuferX! 🎮

Здесь вы можете:
• 🛍️ Покупать эксклюзивные товары
• 🎫 Активировать промокоды
• 💰 Зарабатывать валюту

Выберите действие ниже 👇
    """
    
    bot.send_message(
        message.chat.id,
        welcome_text,
        reply_markup=main_menu()
    )

# Обработчик текстовых сообщений
@bot.message_handler(content_types=['text'])
def handle_text(message):
    user_id = message.from_user.id
    init_user(user_id)
    
    if message.text == '🎮 1-1-BuferX':
        send_buferx_info(message)
    elif message.text == '🛍️ Магазин':
        send_shop(message)
    elif message.text == '🎫 Промокоды':
        send_promocodes_menu(message)
    elif message.text == '💰 Мой баланс':
        send_balance(message)
    elif message.text == '🎁 Мои покупки':
        send_inventory(message)

# Информация о стримере
def send_buferx_info(message):
    text = """
🎮 **BuferX - Стример** 🎮

📺 **Twitch:** https://www.twitch.tv/buferx
📱 **Telegram:** https://t.me/buferx

💫 **Расписание стримов:**
    РАСПИСАНИЕ ОТ МСК
    ВОСКРЕСЕНЬЕ,СРЕДА-ВЫХОДНОЙ
    ⁉️иногда не может быть из за различных причин⁉️
    понедельник,четверг, пятница
    ⬆️13:00-16:00
    Суббота
    ⬆️17:30-20:30
    Вторник
    ⬆️16:00-18:00

🎯 **Игры:** CS2 и многое другое!!
    """
    
    markup = types.InlineKeyboardMarkup()
    btn1 = types.InlineKeyboardButton("📺 Twitch", url="https://www.twitch.tv/buferx")
    btn2 = types.InlineKeyboardButton("📱 Telegram", url="https://t.me/buferx")

    markup.add(btn1, btn2)
    
    bot.send_message(
        message.chat.id,
        text,
        reply_markup=markup,
    )

# Магазин
def send_shop(message):
    text = "🛍️ **Магазин BuferX**\n\nВыберите товар для покупки:"
    
    # Описание товаров
    for item_id, item in items_shop.items():
        text += f"\n\n🎁 **{item['name']}**\n💵 Цена: {item['price']} coins\n📝 {item['description']}"
    
    bot.send_message(
        message.chat.id,
        text,
        reply_markup=shop_menu(),
    )

# Меню промокодов
def send_promocodes_menu(message):
    markup = types.InlineKeyboardMarkup()
    btn1 = types.InlineKeyboardButton("🎫 Активировать промокод", callback_data="activate_promo")
    btn2 = types.InlineKeyboardButton("🎁 Сгенерировать промокод (ADMIN)", callback_data="generate_promo")
    
    markup.add(btn1, btn2)
    
    text = """
🎫 **Промокоды**

Здесь вы можете:
• 🎫 Активировать промокод для получения бонусов
• 🎁 Сгенерировать промокод (только для админов)

💡 Промокоды дают бонусные монеты и эксклюзивные предметы!
    """
    
    bot.send_message(
        message.chat.id,
        text,
        reply_markup=markup
    )

# Баланс пользователя
def send_balance(message):
    user_id = message.from_user.id
    balance = users_data[user_id]["balance"]
    
    text = f"""
💰 **Ваш баланс**

🪙 Монеты: **{balance}**

💡 Зарабатывайте монеты:
• 📺 Просмотр стримов
• 🎫 Активация промокодов
• 🎮 Активность в чате
• 🏆 Участие в конкурсах
    """
    
    bot.send_message(
        message.chat.id,
        text,
    )

# Инвентарь пользователя
def send_inventory(message):
    user_id = message.from_user.id
    inventory = users_data[user_id]["inventory"]
    
    if not inventory:
        text = "🎁 Ваш инвентарь пуст\n\n🛍️ Посетите магазин чтобы сделать первую покупку!"
    else:
        text = "🎁 **Ваши покупки:**\n\n"
        for item in inventory:
            text += f"✅ {item}\n"
    
    bot.send_message(
        message.chat.id,
        text,
        parse_mode='Markdown'
    )

# Обработчик callback-запросов
@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    user_id = call.from_user.id
    init_user(user_id)
    
    if call.data.startswith('buy_'):
        item_id = call.data.replace('buy_', '')
        buy_item(call, item_id)
    elif call.data == 'activate_promo':
        activate_promo(call)
    elif call.data == 'generate_promo':
        generate_promo_admin(call)

# Покупка товара
def buy_item(call, item_id):
    if item_id not in items_shop:
        bot.answer_callback_query(call.id, "Товар не найден!")
        return
    
    item = items_shop[item_id]
    user_balance = users_data[call.from_user.id]["balance"]
    
    if user_balance >= item["price"]:
        users_data[call.from_user.id]["balance"] -= item["price"]
        users_data[call.from_user.id]["inventory"].append(item["name"])
        
        # Обновляем сообщение
        new_text = f"✅ **Покупка успешна!**\n\n🎁 Вы приобрели: **{item['name']}**\n💵 Списано: {item['price']} coins\n💰 Остаток: {users_data[call.from_user.id]['balance']} coins"
        
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=new_text
        )
    else:
        bot.answer_callback_query(
            call.id,
            f"❌ Недостаточно средств! Нужно {item['price']} coins, у вас {user_balance} coins"
        )

# Активация промокода
def activate_promo(call):
    msg = bot.send_message(
        call.message.chat.id,
        "🎫 Введите промокод для активации:"
    )
    bot.register_next_step_handler(msg, process_promo_code)

def process_promo_code(message):
    user_id = message.from_user.id
    promo_code = message.text.upper().strip()
    
    if promo_code in promo_codes and promo_codes[promo_code]["active"]:
        if promo_code not in users_data[user_id]["used_promos"]:
            # Активируем промокод
            reward = promo_codes[promo_code]["reward"]
            users_data[user_id]["balance"] += reward
            users_data[user_id]["used_promos"].append(promo_code)
            
            bot.send_message(
                message.chat.id,
                f"🎉 Промокод активирован!\n\n💎 Награда: +{reward} coins\n💰 Теперь у вас: {users_data[user_id]['balance']} coins"
            )
        else:
            bot.send_message(
                message.chat.id,
                "❌ Вы уже использовали этот промокод!"
            )
    else:
        bot.send_message(
            message.chat.id,
            "❌ Неверный или неактивный промокод!"
        )

def generate_promo_admin(call):
    # Проверка на админа (в реальном боте добавьте нормальную проверку)
    if call.from_user.id != 1359174833:  # Замените на ваш ID
        bot.answer_callback_query(call.id, "❌ Эта функция только для админов!")
        return
    
    new_promo = generate_promo_code()
    promo_codes[new_promo] = {
        "reward": 500,
        "active": True,
        "created_by": call.from_user.id,
        "created_at": datetime.now().isoformat()
    }
    
    # ИСПРАВЛЕННОЕ СООБЩЕНИЕ - убрано parse_mode или исправлены символы
    bot.send_message(
        call.message.chat.id,
        f"🎁 **Новый промокод создан!**\n\n🎫 Код: {new_promo}\n💎 Награда: 500 coins\n\nИспользуйте меню 'Промокоды' для активации"
        # parse_mode='Markdown'  # Убрали или закомментировали
    )

# Команда для админов - создание промокода
@bot.message_handler(commands=['create_promo'])
def create_promo_command(message):
    if message.from_user.id != 1359174833:  # Замените на ваш ID
        return
    
    new_promo = generate_promo_code()
    promo_codes[new_promo] = {
        "reward": 500,
        "active": True,
        "created_by": message.from_user.id,
        "created_at": datetime.now().isoformat()
    }
    
    bot.send_message(
        message.chat.id,
        f"🎁 **Новый промокод создан!**\n\n🎫 Код: `{new_promo}`\n💎 Награда: 500 coins",
        parse_mode='Markdown'
    )

# Запуск бота
if __name__ == "__main__":
    print("Бот запущен...")
    bot.polling(none_stop=True) 