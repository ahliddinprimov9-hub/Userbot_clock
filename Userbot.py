import asyncio
from telethon import TelegramClient, events
import os
from datetime import datetime

# Telegram API ma'lumotlari
api_id = int(os.getenv("API_ID"))
api_hash = os.getenv("API_HASH")
session_name = os.getenv("SESSION", "userbot")

client = TelegramClient(session_name, api_id, api_hash)

# Avto-reply faqat "lic" ga
@client.on(events.NewMessage(pattern="(?i).*", from_users=["lic_username"]))  # lic_username o‘rniga do‘stining username yoz
async def auto_reply(event):
    await event.reply("Salom, men hozir bandman 😊")

# Profilga soat qo‘yish
async def update_clock():
    while True:
        now = datetime.now().strftime("%H:%M")
        try:
            await client(UpdateProfileRequest(
                first_name=f"⏰ {now} | Nik"
            ))
        except Exception as e:
            print("Xato:", e)
        await asyncio.sleep(60)

async def main():
    asyncio.create_task(update_clock())
    await client.run_until_disconnected()

with client:
    client.loop.run_until_complete(main())
