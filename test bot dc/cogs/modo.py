import discord
from discord.ext import commands

class modoCog(commands.Cog):
    def __init__(self, bot):
        self.bot= bot
    @commands.hybrid_command()
    @commands.has_permissions(kick_members=True)
    async def jeter (self, context, member: discord.Member, *, reason=None):
       await member.kick(reason=reason)
       await context.send(f"{member.name} a été exclu(e)")


async def setup(bot):
    await bot.add_cog(modoCog(bot))