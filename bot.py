import os
import discord
from discord.ext import commands

TOKEN = os.getenv("TOKEN")

TARGET_CHANNEL_IDS = [
    1505431689319551046,
    1505432404251377856,
    1505432875582099568,
    1505433158051692594,
    1505433717089501364,
    1505434418737582180,
    1505436617597386783,
    1505437266074403000
]

ALLOWED_PREFIXES = (
    "WTS",
    "WTB",
    "WTT",
    "WTTF"
)

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user} conectado!")

@bot.event
async def on_message(message):

    if message.author.bot:
        return

    if message.channel.id in TARGET_CHANNEL_IDS:

        content = message.content.upper()

        if not content.startswith(ALLOWED_PREFIXES):

            await message.delete()

            warning = await message.channel.send(
                f"{message.author.mention} ⚠️ Tu publicación debe comenzar con: WTB, WTS, WTT o WTTF."
            )

            await warning.delete(delay=10)

    await bot.process_commands(message)

bot.run(TOKEN)