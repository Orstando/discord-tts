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

@bot.hybrid_command(
    name="join",
    description="Join a voice channel"
)
async def join(ctx: commands.Context, channel: discord.VoiceChannel):
    if ctx.voice_client is not None:
        return await ctx.voice_client.move_to(channel)
    else:
        await ctx.send('Already connected to a voice channel.')
        raise commands.CommandError('Already connected to a voice channel.')
    await channel.connect()

@bot.hybrid_command(
    name="skip",
    description="Skip the current TTS"
)
async def skiptts(ctx: commands.Context):
    if ctx.voice_client.is_playing():
        ctx.voice_client.stop()

@bot.event
async def on_message(message: discord.Message):
    if (
        not message.author.id == bot.user.id
        and message.channel.id == config.CHANNEL_ID
        and message.content and not message.content.startswith(bot.command_prefix)
    ):
        # TODO: actually generate tts
        # like yknow
        # the point of the bot
        pass

    await bot.process_commands(message)

bot.run(config.TOKEN)