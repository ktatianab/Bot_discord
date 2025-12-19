#importar librerias
import discord
import os
from dotenv import load_dotenv
from discord.ext import commands


#configuracion basica con prefijo y token

load_dotenv() 
TOKEN = os.getenv('DISCORD_TOKEN')
PREFIJO = os.getenv('DISCORD_PREFIX', '!') 

#Configurar el bot
intents = discord.Intents.default()
intents.message_content = True  # Necesario para leer mensajes

#utilizando la libreria, enviandole el prefijo y lo necesario para leer mensajes
bot = commands.Bot(command_prefix=PREFIJO, intents=intents)

#Evento
@bot.event
    #Cuando este listo
async def on_ready():
        #hacer
    print(f'{bot.user.name} se ha conectado a Discord!')
    print(f'ID del bot: {bot.user.id}')
    print('------')


@bot.command(name='ayuda')
async def ayuda(ctx, comando: str = None):
    """Muestra todos los comandos disponibles"""
    if comando:
        # Mostrar ayuda específica de un comando
        cmd = bot.get_command(comando)
        if cmd:
            embed = discord.Embed(
                title=f"Comando: {PREFIJO}{cmd.name}",
                description=cmd.help or "Sin descripción",
                color=discord.Color.green()
            )
            
            if cmd.aliases:
                embed.add_field(name="Alias", value=", ".join(cmd.aliases))
            
            await ctx.send(embed=embed)
        else:
            await ctx.send(f"❌ Comando '{comando}' no encontrado")
    else:
        # Mostrar todos los comandos
        embed = discord.Embed(
            title="📚 Comandos disponibles",
            description=f"Usa `{PREFIJO}ayuda <comando>` para más información",
            color=discord.Color.purple()
        )
        
        comandos = []
        for cmd in bot.commands:
            if not cmd.hidden:
                comandos.append(f"`{PREFIJO}{cmd.name}` - {cmd.help or 'Sin descripción'}")
        


#Informacion
@bot.command(name='info', aliases=['botinfo', 'sobre'])

async def info(ctx):
    """Muestra información sobre el bot"""
    embed = discord.Embed(
        title=" Información del Bot",
        description=f"Hola, soy **{bot.user.name}**",
        color=discord.Color.blue()
    )
    
    embed.add_field(name="ID", value=bot.user.id, inline=True)
    embed.add_field(name="Creador", value="Tú", inline=True)
    embed.add_field(name="Librería", value="discord.py", inline=True)

    embed.add_field(name="Creado", value=bot.user.created_at.strftime("%d/%m/%Y"), inline=True)
    
    embed.set_thumbnail(url=bot.user.avatar.url)
    embed.set_footer(text=f"Solicitado por {ctx.author.name}")
    
    await ctx.send(embed=embed)

#Comandos:

@bot.command(name='saludar')
async def saludar(ctx, name):
    await ctx.send(f'¡Hola {name}!, soy un bot en desarrollo')



#comando de respuesta
@bot.command(name='acercarse')
async def ping(ctx):
    #Respuesta
     await ctx.send('La conciencia humana es un tragico error de la evolucion, Nos volvimos demasiado conscientes de nosotros mismos, la naturaleza creó un aspecto de la naturaleza separado de sí mismo, somos criaturas que no deberían existir por ley natural. Somos cosas que trabajan bajo la ilusión de tener un yo; una acumulación de sensaciones, experiencias y sentimientos, programados con total seguridad de que cada uno de nosotros es alguien, cuando en realidad todos son nadie. Tal vez lo honorable para nuestra especie sería negar nuestra programación, dejar de reproducirnos, caminar de la mano hacia la extinción.')









#iniciar
if TOKEN is None:
    print("ERROR: No se encontró el TOKEN. Verifica tu archivo .env")
    print("Asegúrate de tener: DISCORD_TOKEN=tu_token_aquí")
else:
    # iniciar
    if __name__ == "__main__":
        print("Iniciando bot...")
        bot.run(TOKEN)