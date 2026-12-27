
import telebot
import psutil
import time
from datetime import timedelta

TOKEN = "___YOUR_BOT_TOKEN___"
bot = telebot.TeleBot(TOKEN)

# Получение информации о системе
def get_system_info():
    logical_cpu = psutil.cpu_count()
    physical_cpu = psutil.cpu_count(logical=False)
    cpu_usage = psutil.cpu_percent(interval=1)

    ram = psutil.virtual_memory()
    ram_used = round(ram.used / (1024 ** 3), 2)
    ram_total = round(ram.total / (1024 ** 3), 2)

    disk = psutil.disk_usage('/')
    disk_used = round(disk.used / (1024 ** 3), 2)
    disk_free = round(disk.free / (1024 ** 3), 2)

    uptime = timedelta(seconds=int(time.time() - psutil.boot_time()))

    return f"""
Отчёт о состоянии системы

Логические процессоры: {logical_cpu}
Физические процессоры: {physical_cpu}
Загрузка процессора: {cpu_usage}%

Оперативная память:
Занято: {ram_used} ГБ
Всего: {ram_total} ГБ

Диск:
Занято: {disk_used} ГБ
Свободно: {disk_free} ГБ

Время работы системы: {uptime}
"""

#start
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет! Напиши /report, чтобы получить информацию о системе.")

#report
@bot.message_handler(commands=['report'])
def report(message):
    info = get_system_info()
    bot.send_message(message.chat.id, info)

print("Бот запущен!")
bot.infinity_polling()
