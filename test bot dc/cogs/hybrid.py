import asyncio
import random
import discord
from discord.ext import commands

class gamesCog(commands.Cog):
   def __init__(self, bot):
      self.bot=bot
   @commands.hybrid_command()
   async def pile_ou_face (self, ctx):
      choix=random.choice(["pile", "face"])
      await ctx.send(f"choix de bot : {choix}")    
   @commands.hybrid_command()
   async def dice (self, ctx):
      coup=random.randint(1, 6)
      await ctx.send(f"le dé et est tombé sur : {coup}") 




async def setup(bot):
    await bot.add_cog(gamesCog(bot)) 
