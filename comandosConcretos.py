from discord.ext import commands
import discord
from comandoAbs import comandoAbs

class saludar(comandoAbs):
    @property
    def nombreComando(self)-> str:
        return "saludar"
    
    @property
    def descripcionComando(self)-> str:
        return "Comando que saluda al usuario y se presenta como bot en desarrollo"
    
 
    
    async def ejecutar(self, ctx: commands.Context, *args) -> None:
        name = args[0] if args else ctx.author.name
        await ctx.send(f'¡Hola {name}!, soy un bot en desarrollo')

    
class acercarse(comandoAbs):
    @property
    def nombreComando(self)-> str:
        return "acercarse"
    
    @property
    def descripcionComando(self)-> str:
        return "Comando que da un mensaje divertido al usuario"
    
    async def ejecutar(self, ctx: commands.Context, *args) -> None:
        await ctx.send('La conciencia humana es un tragico error de la evolucion, Nos volvimos demasiado conscientes de nosotros mismos, la naturaleza creó un aspecto de la naturaleza separado de sí mismo, somos criaturas que no deberían existir por ley natural. Somos cosas que trabajan bajo la ilusión de tener un yo; una acumulación de sensaciones, experiencias y sentimientos, programados con total seguridad de que cada uno de nosotros es alguien, cuando en realidad todos son nadie. Tal vez lo honorable para nuestra especie sería negar nuestra programación, dejar de reproducirnos, caminar de la mano hacia la extinción.')

class info(comandoAbs):
    @property
    def nombreComando(self)-> str:
        return "info"
    
    @property
    def descripcionComando(self)-> str:
        return "Comando que da información sobre el bot al usuario"
    
    async def ejecutar(self, ctx: commands.Context, *args) -> None:
        embed = discord.Embed(
            title=" Información del Bot",
            description=f"Hola, soy **{ctx.bot.user.name}**",
            color=discord.Color.blue()
        )
        
        embed.add_field(name="ID", value=ctx.bot.user.id, inline=True)
        embed.add_field(name="Creador", value="Tú", inline=True)
        embed.add_field(name="Librería", value="discord.py", inline=True)

        embed.add_field(name="Creado", value=ctx.bot.user.created_at.strftime("%d/%m/%Y"), inline=True)
        
        embed.set_thumbnail(url=ctx.bot.user.avatar.url)
        embed.set_footer(text=f"Solicitado por {ctx.author.name}")
        
        await ctx.send(embed=embed)