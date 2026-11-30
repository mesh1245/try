import time
import discord
from discord.ext import commands
from discord import app_commands

class slash(commands.Cog):
  def __init__(self, bot):
    self.bot = bot

  @commands.hybrid_command()
  async def star(self, ctx, nombre:int, message:str):
    await ctx.send(message) 
    for i in range(1, nombre):
      await ctx.send(message)

  @commands.hybrid_command()
  async def wait(self,ctx, secondes :int):
    await ctx.send("Veuillez patienter...")
    time.sleep(secondes)  
    await ctx.send(f"Le temps d'attente de {secondes} secondes est terminé !")
    
  @commands.hybrid_command()
  async def multiplication(self,ctx, a: int, b: int):
    await ctx.send(f"Le résultat de la multiplication de {a} et {b} est : {a * b}")

async def setup(bot):
    await bot.add_cog(slash(bot)) 
