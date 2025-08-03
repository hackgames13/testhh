import discord
import time
import os
from discord.ext import tasks, commands

TOKEN = os.environ['token']

intents = discord.Intents.default()
intents.message_content = True  # Required to access message content

bot = commands.Bot(command_prefix="!", intents=intents)

GUILD_ID = 1401217185661325343
CHANNEL_ID = 1401387190545809531
MESSAGE_ID = 1401662957485686838

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    loop_edit_message.start()  # Start the looping task

@tasks.loop(seconds=6)
async def loop_edit_message():
    global counter
    try:
        guild = bot.get_guild(GUILD_ID)
        if guild is None:
            print("Guild not found.")
            return

        channel = guild.get_channel(CHANNEL_ID)
        if channel is None:
            print("Channel not found.")
            return

        message = await channel.fetch_message(MESSAGE_ID)
        new_content = f"{os.environ['url']}/api/widget?t={int(time.time())}"
        await message.edit(content=new_content)
        print(f"Edited message to: {new_content}")

    except Exception as e:
        print(f"Error editing message: {e}")

bot.run(TOKEN)
