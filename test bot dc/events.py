import discord
import os
from dotenv import load_dotenv
load_dotenv()
token = os.getenv("TOKEN")

client= discord.Client(intents=discord.Intents.all())

@client.event
async def  on_message(message: discord.Message):
    if message.author == client.user:
        return
    elif message.content.lower().startswith("bonjour"):
        await message.channel.send("bonjour, c'est le bot ")
        
@client.event
async def  on_message_delete(message: discord.Message):
        await message.channel.send(f"{message.author.name} a supprimé un message : {message.content}")

@client.event
async def  on_message_edit(before: discord.Message, after: discord.Message):
        await after.channel.send(f"{after.author.name} a modifié un message : {before.content} -> {after.content}")

async def on_ready():
    print("le bot est prêt")
client.run(token=token)