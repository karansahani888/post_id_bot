import asyncio
from telethon import TelegramClient, events
from config import BOT_TOKEN

# Create bot client
bot = TelegramClient("post_id_bot", api_id=0, api_hash="").start(bot_token=BOT_TOKEN)

@bot.on(events.NewMessage)
async def handle_forward(event):
    # Ignore if no forward
    if not event.message.forward:
        await event.reply("❌ Koi forward message nahi mila. Kisi bhi message ko forward karke bhejo.")
        return

    # Extract original message ID
    original_id = event.message.forward.original_id
    await event.reply(f"📌 **Post ID:** `{original_id}`\n\n(Forwarded message ki ID)")

    # Also log to console
    print(f"✅ Post ID sent: {original_id}")

async def main():
    print("🤖 Post ID Bot is running... Send any forwarded message!")
    await bot.start()
    await bot.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())