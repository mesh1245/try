import os
from dotenv import load_dotenv
import discord 
from discord.ext import commands
from keeplive import alive

load_dotenv()
Token = os.getenv('TOKEN')
client= discord.Client(intents=discord.Intents.all())

class meshack (commands.Bot):
     async def setup_hook(self):
          for extension in ["hybrid", "modo", "slash"]:
               await self.load_extension(f"cogs.{extension}")

intents= discord.Intents.all()
bot = meshack(command_prefix="!", intents=intents)

alive()
bot.run(token = Token)

