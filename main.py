import asyncio
import os
from telethon import TelegramClient, events

BOT_TOKEN = os.getenv("BOT_TOKEN")
API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")

bot = TelegramClient("post_id_bot", API_ID, API_HASH).start(bot_token=BOT_TOKEN)

@bot.on(events.NewMessage)
async def handle_forward(event):
    if not event.message.forward:
        await event.reply("❌ Koi forward message nahi mila. Kisi bhi message ko forward karke bhejo.")
        return
    original_id = event.message.forward.original_id
    await event.reply(f"📌 **Post ID:** `{original_id}`")
    print(f"✅ Post ID sent: {original_id}")

async def main():
    print("🤖 Post ID Bot is running... Send any forwarded message!")
    await bot.start()
    await bot.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())