import asyncio
import json
from aiogram import Bot, Dispatcher, types, F
from aiogram.types import WebAppInfo, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

# ================= SOZLAMALAR =================
BOT_TOKEN = "9243510463:AAGKGiSKGPjk7ZDmZ1sMubYmiDBybSr28JU"
ADMIN_ID = 7984427079
WEBAPP_URL = "https://vercel.app"
# ==============================================

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

pending_orders = {}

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
        "Выберите нужный раздел (Stars, Premium или NFT) по кнопке ниже 👇",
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
        f"📸 Отправьте скриншот чека в этот чат для подтверждения оплаты.",
        parse_mode="Markdown"
    )

    admin_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅ Подтвердить оплату", callback_data=f"approve_{price}")]
    ])
    await bot.send_message(
        ADMIN_ID,
        f"🆕 Новый заказ!\nТовар: {data['title']}\nСумма: {price} сум\nКому: {username}",
        reply_markup=admin_kb
    )

@dp.message(F.photo)
async def handle_photo(message: types.Message):
    await message.forward(ADMIN_ID)
    await message.answer("📸 Чек получен! Ожидайте подтверждения.")

@dp.callback_query(F.data.startswith("approve_"))
async def approve_order(callback: types.CallbackQuery):
    price = int(callback.data.split("_")[1])
    if price in pending_orders:
        order = pending_orders.pop(price)
        await bot.send_message(
            order["user_id"],
            f"🎉 Оплата подтверждена! Товар **{order['title']}** отправлен на **{order['username']}**!",
            parse_mode="Markdown"
        )
        await callback.message.edit_text(f"✅ Заказ ({order['title']}) подтвержден!")
    else:
        await callback.answer("Заказ уже обработан.", show_alert=True)

async def main():
    print("Bot ishga tushdi!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
