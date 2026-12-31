import discord
from discord.ext import commands

import config

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="t+", intents=intents)
bot.run(config.TOKEN)