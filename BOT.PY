import discord
from discord.ext import commands

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Online as {bot.user}")

@bot.command()
async def raidtest(ctx):
    await ctx.send("🚨 RAID SIMULATION STARTED")
    await ctx.send("Testing anti-raid protection...")
    await ctx.send("✅ Simulation complete!")

bot.run("DISCORD_TOKEN.")
