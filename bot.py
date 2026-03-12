from telethon import TelegramClient, events

# Telegram API details
api_id = 6339346924
api_hash = "bc431c103a0b4404875196451c2a44ea"

# Telegram group username
group = "tc1minute"

# Jahan notification bhejna hai
user = "@Piyush_20067"

win_count = 0

client = TelegramClient("session", api_id, api_hash)

@client.on(events.NewMessage(chats=group))
async def handler(event):
    global win_count

    text = event.raw_text.upper()

    if "WIN" in text:
        win_count += 1
        print("WIN:", win_count)

        if win_count >= 5:
            await client.send_message(user, "🔥 5 Continuous WIN ho gaye!")
            win_count = 0

    elif "PERIOD" in text:
        win_count = 0

print("Bot is running...")

client.start()
client.run_until_disconnected()
