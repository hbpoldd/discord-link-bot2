import discord
import re
import requests
import os

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

def shorten_url(url):
    try:
        response = requests.get(
            "https://tinyurl.com/api-create.php",
            params={"url": url}
        )
        return response.text
    except:
        return None

@client.event
async def on_ready():
    print(f'Zalogowano jako {client.user}')

@client.event
async def on_message(message):
    if message.author.bot:
        return

    urls = re.findall(r"(https?://[^\s]+)", message.content)

    for url in urls:
        if len(url) > 30:
            short = shorten_url(url)
            if short:
                await message.reply(f"Skrócony link: {short}")

client.run(TOKEN)