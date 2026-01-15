import telebot

    # Замени 'TOKEN' на токен твоего бота
    # Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot("TOKEN")

@bot.message_handler(commands=['eco'])
def eco_hint(message):
    bot.reply_to(message, "Вот советы, как можно сортировать отходы: ............") 
    with open(r'C:\Users\rearzty\Desktop\kodland lessons\eco_bot\sort.png', 'rb') as f:  
        bot.send_photo(message.chat.id, f) 


bot.polling()
