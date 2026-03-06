import telebot
from config import keys, TOKEN
from extensions import APIException, ValueConverter


bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=['start', 'help'])
def help_command(message: telebot.types.Message):
    text = ('Привет! Чтобы конвертировать валюту, отправьте сообщение в таком формате:'
           '<название валюты> <в какую валюту конвертировать> <количество>. Например:',
           '"доллар рубль 100". Доступные валюты смотрите командой /values.')
    bot.reply_to(message, '\n'.join(text))

@bot.message_handler(commands=['values'])
def show_available_currencies(message: telebot.types.Message):
    text = 'Доступные валюты:\n' + '\n'.join(keys.keys())
    bot.reply_to(message, text)

@bot.message_handler(content_types=['text'])
def convert(message: telebot.types.Message):
    try:
        values = message.text.lower().split()
        if len(values) != 3:
            raise APIException('Ошибка формата. Используйте шаблон: валюта1 валюта2 сумма.')
        
        base, quote, amount = values
        result = ValueConverter.get_price(base, quote, amount)
        formatted_result = f'{amount} {base} равняется приблизительно {result:.2f} {quote}'
        bot.reply_to(message, formatted_result)
    except APIException as e:
        bot.reply_to(message, f'Ошибка: {e}')

bot.polling(non_stop=True)