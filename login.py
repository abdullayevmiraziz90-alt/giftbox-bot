from telethon.sync import TelegramClient
api_id = 36672604
api_hash = "10c4b4ddd3f4121353a53fd4594d6707"
with TelegramClient("card_session", api_id, api_hash) as client:
    print("Tayyor! card_session.session yaratildi.")
