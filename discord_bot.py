import datetime
import os
import discord
from discord.ext import commands
from discord import app_commands
from dotenv import load_dotenv
import io
import torch
import pytz
from inference import Abstract2Title

DEVICE_NAME = "cpu"
device = torch.device(DEVICE_NAME)

# Load environment variables
load_dotenv()

# Discord bot code
TOKEN = os.getenv('DISCORD_TOKEN')
bot = commands.Bot(command_prefix='!', intents=discord.Intents.all())
def get_title(text):
    model = Abstract2Title('model')
    result = model(text)
    return result
@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} commands")
    except Exception as e:
        print(e)

@bot.tree.command(name='clear')
@app_commands.describe()
async def clear_messages(ctx):
    channel = ctx.channel
    messages = []
    utc_now = datetime.datetime.utcnow().replace(tzinfo=pytz.utc)
    async for message in channel.history(limit=None):
        if (utc_now - message.created_at).days < 14:
            messages.append(message)
    print(f"Deleting {len(messages)} messages")
    while messages:
        batch = messages[:100]
        messages = messages[100:]
        await channel.delete_messages(batch)
    await ctx.response.send_message("messages deleted please refresh")
  
    
@bot.tree.command(name="generate_title")
@app_commands.describe(text="Provide an abstract to give the title")
async def summarize(ctx, text: str):
    await ctx.response.defer()
    try:
        from inference import Abstract2Title
        model = Abstract2Title('model')

        res = model(text)
        await ctx.followup.send(res)
    except Exception as e:
        await ctx.response.send_message(content=f"An error occurred: {str(e)}")
bot.run(TOKEN)
bot.run(TOKEN)
