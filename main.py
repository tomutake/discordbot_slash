import discord
from discord.ext import commands
from discord import app_commands
import os
from dotenv import load_dotenv


load_dotenv()
TOKEN = os.getenv("Token")

bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())
intents = discord.Intents.default()


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    new_activity = f"テスト"
    await bot.change_presence(activity=discord.Game(new_activity))
    await bot.tree.sync()


@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")


@bot.tree.command(name="hello", description="say hello")
async def hello(interaction: discord.Interaction):
    await interaction.response.send_message("hello!")


bot.run(TOKEN)
