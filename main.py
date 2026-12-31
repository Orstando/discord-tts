import discord
from discord.ext import commands

import config

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="tts+", intents=intents)

@bot.event
async def on_ready():
    print(f'Logged on as {bot.user}!')
    await bot.tree.sync(guild=bot.get_guild(config.TEST_GUILD)) # quicker guild sync for testing
    print("Synced to guild")
    await bot.tree.sync()
    print("Synced!")

@bot.event
async def on_message(message: discord.Message):
    await bot.process_commands(message)

bot.run(config.TOKEN)