import asyncio
import json
import os
import aiohttp
from aiohttp import web
from aiogram import Bot, Dispatcher, types, F
from aiogram.types import WebAppInfo, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

# ================= SOZLAMALAR =================
BOT_TOKEN = "9243510463:AAGKGiSKGPjk7ZDmZ1sMubYmiDBybSr28JU"
ADMIN_ID = 7984427079
WEBAPP_URL = "https://vercel.app"

# Fragment API / Avto-Stars xizmati kaliti (ixtiyoriy, avto-yuborish uchun)
FRAGMENT_API_URL = "https://fragment-api.com"
FRAGMENT_API_KEY = "SIZNING_FRAGMENT_API_KEY"
# ==============================================

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
pending_orders = {}

# Fragment API orqali Starslarni avtomatik yuborish
async def send_stars_automatically(username: str, stars_amount: int) -> bool:
    if not FRAGMENT_API_KEY or FRAGMENT_API_KEY == "SIZNING_FRAGMENT_API_KEY":
        return False
    clean_username = username.replace("@", "")
    headers = {
        "Authorization": f"Bearer {FRAGMENT_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {"username": clean_username, "quantity": stars_amount}
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(FRAGMENT_API_URL, json=payload, headers=headers) as resp:
                return resp.status == 200
    except Exception as e:
        print(f"Fragment API xatosi: {e}")
        return False

@dp.message(F.text == "/start")
async def start_cmd(message: types.Message):
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🎁 Открыть GIFTBOXTASHKENT", web_app=WebAppInfo(url=WEBAPP_URL))]
        ],
        resize_keyboard=True
    )
    await message.answer(
        "👋 Добро пожаловать в **GIFTBOXTASHKENT**!\n\n"
        "Выберите нужный раздел (**Stars**, **Premium** или **NFT**) по кнопке ниже 👇",
        reply_markup=kb,
        parse_mode="Markdown"
    )

@dp.message(F.web_app_data)
async def handle_webapp_data(message: types.Message):
    data = json.loads(message.web_app_data.data)
    price = int(data["price"])
    username = data["username"]
    item_type = data.get("type", "stars")
    amount = int(data.get("amount", 0))

    pending_orders[price] = {
        "user_id": message.from_user.id,
        "username": username,
        "title": data["title"],
        "type": item_type,
        "amount": amount
    }

    await message.answer(
        f"⏳ **Заявка принята!**\n\n"
        f"📦 Товар: **{data['title']}**\n"
        f"💰 Сумма к оплате: **{price:,} сум**\n"
        f"👤 Получатель: **{username}**\n\n"
        f"📸 Отправьте скриншот чека в этот чат. После подтверждения товар зачислится автоматически!",
        parse_mode="Markdown"
    )

    admin_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅ Подтвердить и отправить", callback_data=f"approve_{price}")]
    ])
    await bot.send_message(
        ADMIN_ID,
        f"🆕 Новый заказ!\nТовар: {data['title']}\nСумма: {price} сум\nКому: {username}",
        reply_markup=admin_kb
    )

@dp.message(F.photo)
async def handle_photo(message: types.Message):
    await message.forward(ADMIN_ID)
    await message.answer("📸 Чек получен! Ожидайте подтверждения оплаты.")

@dp.callback_query(F.data.startswith("approve_"))
async def approve_order(callback: types.CallbackQuery):
    price = int(callback.data.split("_")[1])
    if price in pending_orders:
        order = pending_orders.pop(price)
        auto_sent = False
        if order["type"] == "stars" and order["amount"] > 0:
            auto_sent = await send_stars_automatically(order["username"], order["amount"])

        status_text = "автоматически отправлены через API!" if auto_sent else "подтверждена, заказ выполнен!"
        await bot.send_message(
            order["user_id"],
            f"🎉 Оплата за **{order['title']}** {status_text}\n👤 Получатель: **{order['username']}**",
            parse_mode="Markdown"
        )
        await callback.message.edit_text(f"✅ Заказ ({order['title']} -> {order['username']}) выполнен!")
    else:
        await callback.answer("Заказ уже обработан.", show_alert=True)

# Render 24/7 uyg'oq turishi uchun kichik veb-server
async def health_check(request):
    return web.Response(text="GIFTBOXTASHKENT Bot is running 24/7!")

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
    print("Bot 24/7 rejimda ishga tushdi!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
