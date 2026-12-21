import asyncio
import json
import os
from aiohttp import web
from aiogram import Bot, Dispatcher, types, F
from aiogram.types import WebAppInfo, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = "9243510463:AAGKGiSKGPjk7ZDmZ1sMubYmiDBybSr28JU"
ADMIN_ID = 7984427079
WEBAPP_URL = "https://www.giftboxtashkent.com"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
pending_orders = {}

@dp.message(F.text == "/start")
async def start_cmd(message: types.Message):
    kb = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="🎁 Открыть GIFTBOXTASHKENT", web_app=WebAppInfo(url=WEBAPP_URL))]],
        resize_keyboard=True
    )
    await message.answer(
        "👋 Добро пожаловать в **GIFTBOXTASHKENT**!\n\n"
        "Выберите нужный товар (**Stars**, **Premium** или **NFT**) по кнопке ниже 👇",
        reply_markup=kb,
        parse_mode="Markdown"
    )

@dp.message(F.web_app_data)
async def handle_webapp_data(message: types.Message):
    data = json.loads(message.web_app_data.data)
    price = int(data["price"])
    username = data["username"]

    pending_orders[price] = {
        "user_id": message.from_user.id,
        "username": username,
        "title": data["title"]
    }

    await message.answer(
        f"⏳ **Заявка принята!**\n\n"
        f"📦 Товар: **{data['title']}**\n"
        f"💰 Сумма: **{price:,} сум**\n"
        f"👤 Получатель: **{username}**\n\n"
        f"📸 Отправьте скриншот чека в этот чат. После проверки товар будет отправлен!",
        parse_mode="Markdown"
    )

    admin_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅ Подтвердить оплату", callback_data=f"approve_{price}")]
    ])
    await bot.send_message(
        ADMIN_ID,
        f"🆕 Новый заказ!\nТовар: {data['title']}\nСумма: {price:,} сум\nКому: {username}",
        reply_markup=admin_kb
    )

@dp.message(F.photo)
async def handle_photo(message: types.Message):
    await message.forward(ADMIN_ID)
    await message.answer("📸 Чек получен! Ожидайте подтверждения от администратора.")

@dp.callback_query(F.data.startswith("approve_"))
async def approve_order(callback: types.CallbackQuery):
    price = int(callback.data.split("_")[1])
    if price in pending_orders:
        order = pending_orders.pop(price)
        await bot.send_message(
            order["user_id"],
            f"🎉 Оплата подтверждена! Товар **{order['title']}** отправлен на аккаунт **{order['username']}**!",
            parse_mode="Markdown"
        )
        await callback.message.edit_text(f"✅ Заказ ({order['title']} -> {order['username']}) выполнен!")
    else:
        await callback.answer("Заказ уже обработан.", show_alert=True)

async def health_check(request):
    return web.Response(text="OK")

async def start_web_server():
    app = web.Application()
    app.router.add_get("/", health_check)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", 10000))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()

async def main():
    await start_web_server()
    print("Bot ishga tushdi!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
