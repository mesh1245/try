   @commands.hybrid_command()
   async def numguess (self,ctx ):
      guess=random.randint(1, 100)    
      while True:
         try:
            msg = await self.bot.wait_for("message", timeout = 30, check=lambda m: m.author == ctx.author and m.channel == ctx.channel)
            nombre = int(msg.content)
            if nombre == guess:
              await ctx.send(f"le nombre caché etait {guess}")
              break
            elif nombre < guess:
              await ctx.send(f"le nombre caché est plus grand!")
            elif nombre > guess:
              await ctx.send(f"le nombre caché est plus petit")
         except ValueError: 
            await ctx.send("entrez un nombre valide!") 
         except asyncio.TimeoutError:
            await ctx.send("Temps écoulé! partie terminée")
            return
