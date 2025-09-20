from telethon import TelegramClient, events

api_id = 12345  # Ganti dengan API ID kamu
api_hash = "your_api_hash_here"  # Ganti dengan API Hash kamu

client = TelegramClient("my_tg_userbot", api_id, api_hash)

@client.on(events.NewMessage(pattern='/start'))
async def handler(event):
    await event.reply("Hello, this is a Telethon Userbot!")

client.start()
client.run_until_disconnected()
